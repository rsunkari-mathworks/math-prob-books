<a id="chapter-4"></a>

# Chapter 4. Sequences miss points

<a id="why-nets-and-filters"></a>

## Why nets and filters

*Part II of this volume is the workbook* Nets and Filters *(v2), renumbered and set in the house format. Its Part $p$ ($p=1,\dots,7$) is Chapter $p+3$ here, with the problems in the same order; its Part 0 is the toolkit and Chapters 1–3; its Epilogue is Section [10B](#section-10b). The complete old-to-new map is in the introduction to this volume.*

**What this part is about.** Sequences describe the topology of metric spaces completely, but they do not describe topology in general; Chapter 4 shows exactly where they fail. There are two standard repairs. *Nets* (Moore and Smith, 1922) keep the picture of a moving point and replace the positive integers by an arbitrary directed set. *Filters* (Cartan, 1937) forget the motion and keep only the record of which sets are eventually entered. The two languages prove the same theorems, and Problem [5.4](#problem-5-4) makes that statement precise.

The thesis of this part is that **nets are the more intuitive language, but filters are the more fundamental one.** You will prove this in five specific senses.

1. **Filters are intrinsic.** A filter on $X$ is a family of subsets of $X$; it needs no external index set. The filters on $X$ form a set, while the nets in $X$ do not ([5.5](#problem-5-5)).
2. **Filters are canonical.** Many different nets produce the same filter, and everything topology can detect about a net is already recorded in its filter ([5.2](#problem-5-2)–[5.4](#problem-5-4), [6.1](#problem-6-1)).
3. **Refinement is simpler than subnets.** The literature uses three different definitions of "subnet". All of them are governed by a single relation between filters: inclusion ([7.3](#problem-7-3)).
4. **Maximal objects exist directly.** Ultrafilters come straight from Zorn's lemma ([8.3](#problem-8-3)). The matching statement for nets, that every net has a universal subnet, is proved by passing through ultrafilters ([8.6](#problem-8-6)).
5. **Filters can be points, and can go where topology cannot.** Ultrafilters are the points of the compact space $\beta D$ (Section [9B](#section-9b)). Filters are also the natural language of Cauchy completeness and of convergence notions that come from no topology at all (Chapter [10](#chapter-10)).

Nets remain valuable. They let you pick witness points, they match how analysts already think (unordered sums in [4.7](#problem-4-7), Riemann sums in [10.3](#problem-10-3)), and some arguments are more transparent with them. The goal is fluency in both languages, together with a clear understanding of which one carries the structure.

**One theorem, three proofs.** You only appreciate a new method after seeing what it replaces. So many theorems in this part are proved up to three ways: **traditionally** (with open covers, bases and the finite intersection property), **with nets**, and **with filters**. Several traditional proofs were already given in Part I; the Three proofs problems ask you to recall them and compare. After each set of proofs you are asked what each one needed: a choice of points, a subnet, Zorn's lemma, a product theorem, or nothing at all. Problem [10.7](#problem-10-7) collects the answers into a single ledger.

| Theorem | Traditional | Nets | Filters |
|---|---|---|---|
| Maps into products and initial topologies | [2.1](#problem-2-1)(b), [2.2](#problem-2-2)(c) | [6.7](#problem-6-7)(d) | [6.7](#problem-6-7)(b) |
| Continuous images of compact spaces | [3.4](#problem-3-4)(a) | [7.7](#problem-7-7)(b) | [7.7](#problem-7-7)(a) |
| Closed subsets of compact spaces; compact subsets of Hausdorff spaces; closed maps | [3.4](#problem-3-4)(a), (c), recalled in [7.9](#problem-7-9) | [7.9](#problem-7-9) | [7.9](#problem-7-9) |
| Closed projections $X\times K\to X$ | [7.5](#problem-7-5)(c), by the tube lemma [3.5](#problem-3-5)(a) | [7.5](#problem-7-5)(a) | [7.5](#problem-7-5)(b) |
| $[0,1]$ and $[0,\omega_1]$ are compact | [3.5](#problem-3-5)(c) (recalled in [7.10](#problem-7-10)(a)), [7.8](#problem-7-8)(d) | [7.10](#problem-7-10)(c) | [7.10](#problem-7-10)(b), [7.8](#problem-7-8)(e) |
| Tychonoff's theorem | [9.1](#problem-9-1) (recalling [3.5](#problem-3-5)(b)), [9.2](#problem-9-2) | [9.4](#problem-9-4) | [9.3](#problem-9-3) |
| $\beta D$ is compact | [9.8](#problem-9-8) (via Tychonoff) | — | [9.7](#problem-9-7) |
| Uniqueness of continuous extensions | [9.9](#problem-9-9)(c) | [9.9](#problem-9-9)(e) | — |

**Roadmap.**

- **Preliminaries.** The toolkit and Part I supply them: Zorn's lemma ([T1](#toolkit-t1)), countable unions ([T2](#toolkit-t2)), the first uncountable ordinal ([T3](#toolkit-t3)), order topologies ([1.5](#problem-1-5)), the product topology ([2.2](#problem-2-2)), compactness basics ([3.4](#problem-3-4), [3.5](#problem-3-5)) and countability ([3.7](#problem-3-7)).
- **Chapter 4. Sequences miss points.** Nets detect closure and continuity; when sequences suffice; unordered sums.
- **Chapter 5. The information a net carries.** Tail filters; every filter is a tail filter.
- **Chapter 6. Topology in filter language.** Neighborhoods, continuity, limits from analysis, closure, separation, products, initial topologies.
- **Chapter 7. Clustering, subnets, and compactness.** Subnets are refinements; four faces of compactness; closed projections and their converse; classical compactness facts and the compactness of $[0,1]$, each proved three ways.
- **Chapter 8. Ultrafilters and universal nets.** The dichotomy, the ultrafilter lemma, universal subnets, ultralimits.
- **Chapter 9. Tychonoff's theorem and ultrafilters as points.** Tychonoff's theorem four ways (tube lemma for finite products, Alexander's subbase lemma, ultrafilters, universal nets) and its converse to choice; the Stone–Čech compactification of a discrete space.
- **Chapter 10. Beyond topology.** Cauchy filters, Riemann sums, convergence spaces, and a convergence that no topology produces. Section 10B: the dictionary, a ledger comparing all the multiple proofs, and what each language is for.

**Prerequisites.** The toolkit and Chapters 1–3. Problem [10.5](#problem-10-5) additionally uses null sets in $[0,1]$, which are defined just before it.

**How to work.** Prove the numbered claims in order; a later problem may use earlier ones. Lettered parts (a), (b), … are steps to be done in order. Parts tagged *(Harder.)* are harder or less scaffolded than the rest of their problem. On a first pass you may skip [5.5](#problem-5-5), [7.6](#problem-7-6), [9.2](#problem-9-2), [9.5](#problem-9-5), [9.8](#problem-9-8), [10.5](#problem-10-5) and the *(Harder.)* parts, **but not [7.3](#problem-7-3) and [8.6](#problem-8-6), which carry the main argument of Part II.** The Hints and Solutions file has a hint for every non-routine problem, followed by a condensed solution. Try each problem before reading its hint.

**Core proof path for Part II.** [4.2](#problem-4-2), [4.3](#problem-4-3), [4.5](#problem-4-5); [5.4](#problem-5-4); [6.1](#problem-6-1), [6.2](#problem-6-2), [6.6](#problem-6-6), [6.7](#problem-6-7); [7.1](#problem-7-1), [7.3](#problem-7-3), [7.4](#problem-7-4); [8.1](#problem-8-1)–[8.3](#problem-8-3), [8.5](#problem-8-5), [8.6](#problem-8-6); [9.3](#problem-9-3), [9.6](#problem-9-6), [9.7](#problem-9-7), [9.9](#problem-9-9); [10.1](#problem-10-1), [10.2](#problem-10-2), [10.4](#problem-10-4). Each chapter's Core proof path says what these problems prove and what depends on them.

**Suggested routes.**

- *Full course (about one semester):* everything, with the toolkit and Chapters 1–3 assigned as review.
- *Short course (6–8 weeks):* Chapters 4–9, omitting [4.7](#problem-4-7), [5.5](#problem-5-5), [6.7](#problem-6-7), [7.6](#problem-7-6), [7.8](#problem-7-8), [8.7](#problem-8-7)–[8.8](#problem-8-8), [9.2](#problem-9-2), [9.5](#problem-9-5), [9.8](#problem-9-8), [9.10](#problem-9-10)–[9.11](#problem-9-11). Keep at least one multiple-proof problem from each of Chapters 7 and 9 (for example [7.5](#problem-7-5), [7.10](#problem-7-10), [9.1](#problem-9-1) and [9.3](#problem-9-3)–[9.4](#problem-9-4)). Read the statement of [6.7](#problem-6-7)(a) even on this route: it is the net and filter half of export E12, which Part III and the analysis series use.
- *Self-study:* the toolkit and Part I as needed, then in order. After Problem [5.4](#problem-5-4), use filters as your default language and nets when indexing or selecting points helps.

**Conventions and notation.**

- The conventions of Part I hold throughout: a *neighborhood* of $x$ is any set containing an open set containing $x$, continuity and the Hausdorff property are as in Chapter 1, and compact spaces need not be Hausdorff.
- $\mathcal P(X)$ is the set of all subsets of $X$, and $\mathbf 1_F$ is the indicator function of $F$.
- **"Filter" always means proper filter** (defined in Chapter 5). A filter $\mathcal G$ *refines* (or is *finer than*) $\mathcal F$ if $\mathcal F\subseteq\mathcal G$; it is a *strict refinement* if $\mathcal F\subsetneq\mathcal G$.
- Subnets follow Kelley's convention, stated in Chapter 7.
- We work in ordinary set theory with the axiom of choice, but we flag where choice is used. *Nets and Filters* lists [T2](#toolkit-t2), [T1](#toolkit-t1), [T3](#toolkit-t3), [4.5](#problem-4-5), [7.7](#problem-7-7)(b), [8.3](#problem-8-3), [9.2](#problem-9-2), [9.3](#problem-9-3) and [10.2](#problem-10-2). This volume also flags the indirect uses: countable choice enters [4.1](#problem-4-1)(b), [4.4](#problem-4-4)(a), [4.6](#problem-4-6)(b), [4.7](#problem-4-7)(b) and [7.8](#problem-7-8)(b), (f) through the countable-union facts [T2](#toolkit-t2) and [T3](#toolkit-t3)(c), and enters [6.3](#problem-6-3)(d)–(e) directly; Zorn's lemma enters through the ultrafilter lemma wherever [8.3](#problem-8-3) is applied. Each use is tagged *(Choice: …)* in the text, as in Part I.

**The dictionary.** As you work, fill in the middle column, "Filter language", with the filter-side meaning of each net notion. The right-hand column tells you which problem settles each row, and each checkpoint tells you which rows you can now fill in. The completed table is in the Hints and Solutions file.

| Net language | Filter language (fill in) | Settled in |
|---|---|---|
| the net $(x_d)_{d\in D}$ | | [5.1](#problem-5-1) |
| eventually in $B$ | | [5.1](#problem-5-1) |
| two nets that "do the same thing" | | [5.4](#problem-5-4) |
| converges to $p$ | | [6.1](#problem-6-1) |
| the image net $(f(x_d))$ | | [6.2](#problem-6-2) |
| frequently in $B$ | | [7.1](#problem-7-1) |
| cluster point | | [7.1](#problem-7-1) |
| subnet | | [7.3](#problem-7-3) |
| universal net | | [8.2](#problem-8-2) |
| every net has a universal subnet | | [8.6](#problem-8-6) |
| Cauchy net | | [10.1](#problem-10-1) |

**Sources.**

- Pete L. Clark, [*Convergence*](https://www.mimuw.edu.pl/~mis/AF2/convergence.pdf), especially §§3–6. This part uses Clark as a mathematical reference, not as its order of presentation: it moves the net–filter correspondence forward and develops compactness primarily in filter language.
- J. L. Kelley, *General Topology* (1955), Chapter 2, for nets, subnets and universal nets; and "The Tychonoff product theorem implies the axiom of choice", *Fund. Math.* 37 (1950).
- S. Willard, *General Topology* (1970), §§11–12, for the order-preserving subnet convention and filters.
- J. F. Aarnes and P. R. Andenæs, "On nets and filters", *Math. Scand.* 31 (1972), for subnets defined by tail filters.
- J. R. Munkres, *Topology* (2nd ed., 2000), §26 and §37, for the tube lemma and a traditional proof of Tychonoff's theorem; J. W. Alexander, "Ordered sets, complexes and the problem of compactification", *Proc. Nat. Acad. Sci.* 25 (1939), for the subbase lemma.
- N. Bourbaki, *General Topology*, Chapter I, for the filter-first development, and Chapter II for uniform spaces, where Cauchy filters live in general.

## Core proof path

- **[4.2](#problem-4-2)**: Nets detect closure, and the net is built without choice, by indexing over all pairs (neighborhood, point). The closure arguments of [6.4](#problem-6-4), [7.5](#problem-7-5)(a) and [7.9](#problem-7-9) start here.
- **[4.3](#problem-4-3)**: Nets detect continuity. Used in the net proofs of [6.7](#problem-6-7)(d) and [9.9](#problem-9-9)(e).
- **[4.5](#problem-4-5)**: Sequences suffice exactly where neighborhood bases are countable. This explains which of Part I's sequence arguments were legitimate ([Exit 3](#exit-3)).
- **Three proofs:** none in this chapter. Problems [4.1](#problem-4-1), [4.4](#problem-4-4) and [4.6](#problem-4-6) are the counterexamples to which Chapters 7 and 9 return ([7.8](#problem-7-8), [9.10](#problem-9-10)).

*Question.* Can we approach a point by meeting any finite collection of requirements, even if no sequence can do it?

**Definitions.** A *preorder* is a reflexive, transitive relation. A nonempty preordered set $(D,\le)$ is **directed** if any two indices have a common upper bound. A **net** in $X$ is a function $D\to X$, written $(x_d)_{d\in D}$. It is **eventually in** $B$ if some $d_0$ satisfies $x_d\in B$ for every $d\ge d_0$. It **converges** to $p$ if it is eventually in every neighborhood of $p$. A sequence is a net indexed by $\mathbb N$ in its usual order.

**Example.** Order the finite subsets of a set $I$ by inclusion. The union of two finite sets is a common upper bound. This lets a net treat each finite collection of coordinates as a separate requirement.

<a id="problem-4-1"></a>

**Problem 4.1 [Core: where sequences fail] ★**

Give $\{0,1\}$ the discrete topology, let $I$ be uncountable, and give $X=\{0,1\}^I$ the product topology ([2.2](#problem-2-2)). The **support** of $x\in X$ is $\{i:x_i=1\}$. Let $A$ consist of the points of finite support.

- **(a)** Show that the all-ones point $\mathbf 1$ is in $\overline A$.
- **(b)** Show that $\mathbf 1$ is not the limit of any sequence from $A$. *(Choice: countable, through [T2](#toolkit-t2).)*
- **(c)** Show that the net $x_F=\mathbf 1_F$, indexed by the finite $F\subseteq I$, converges to $\mathbf 1$.

<a id="problem-4-2"></a>

**Problem 4.2 [Core: nets detect closure] ★★**

Prove that $p\in\overline A$ exactly when some net in $A$ converges to $p$.

- **(a)** For "if", show that a net in $A$ converging to $p$ puts a point of $A$ in every neighborhood of $p$, and use [1.2](#problem-1-2)(a).
- **(b)** For "only if", construct the net. Use the pairs $(U,a)$ with $U$ an open neighborhood of $p$ and $a\in A\cap U$, preordered so that smaller neighborhoods come later. Show that this preorder is directed and that $x_{(U,a)}=a$ converges to $p$.
- **(c)** Why use all such pairs rather than choosing one point for each neighborhood?

<a id="problem-4-3"></a>

**Problem 4.3 [Core: nets detect continuity] ★**

Prove that $f:X\to Y$ is continuous exactly when, for every $p$, it takes every net converging to $p$ to a net converging to $f(p)$.

- **(a)** Prove the forward implication from the definitions.
- **(b)** For the converse, use [4.2](#problem-4-2) to show that $f(\overline A)\subseteq\overline{f(A)}$ for every $A\subseteq X$, and apply [1.3](#problem-1-3)(a)(iv).

<a id="problem-4-4"></a>

**Problem 4.4 [Transfer: a sequence test gives the wrong answer] ★★**

In the space of [4.1](#problem-4-1), let $S$ consist of the points of at most countable support.

- **(a)** Show that whenever a sequence from $S$ converges, its limit lies in $S$, but that $S$ is not closed. *(Choice: countable, through [T2](#toolkit-t2).)*
- **(b)** Call $U$ **sequentially open** if every sequence converging (in the original topology) to a point of $U$ is eventually in $U$. Prove that the sequentially open sets form a topology, and that $X\setminus S$ is open in it.
- **(c)** Show that the original topology and the sequentially open topology are **different topologies with exactly the same convergent sequences and limits**.

<a id="problem-4-5"></a>

**Problem 4.5 [Core: where sequences suffice] ★**

Recall from Chapter 1 that $p$ has a *countable neighborhood base* if there are neighborhoods $V_1,V_2,\dots$ of $p$ such that every neighborhood of $p$ contains some $V_n$; a space is *first countable* ([3.7](#problem-3-7)) when every point has one. Recall also that $f$ is *continuous at $p$* if $f^{-1}(W)$ is a neighborhood of $p$ for every neighborhood $W$ of $f(p)$.

- **(a)** Show that a countable neighborhood base can be taken to be decreasing.
- **(b)** If $p$ has a countable neighborhood base, show that $p\in\overline A$ exactly when some sequence in $A$ converges to $p$. *(Choice: countable.)*
- **(c)** Under the same hypothesis, show that $f$ is continuous at $p$ exactly when $f(x_n)\to f(p)$ for every sequence $x_n\to p$. *(Choice: countable.)*
- **(d)** Recall from [3.7](#problem-3-7)(a) that every point of a metric space has a countable neighborhood base, and compare (b) with the metric argument of [Exit 3](#exit-3)(b).
- **(e)** Deduce from [4.1](#problem-4-1) that the point $\mathbf 1\in\{0,1\}^I$ has no countable neighborhood base when $I$ is uncountable.

<a id="problem-4-6"></a>

**Problem 4.6 [Transfer: a point at the end of a long line] ★★**

Give $[0,\omega_1]$ its order topology ([T3](#toolkit-t3), [1.5](#problem-1-5)).

- **(a)** Show that $\omega_1\in\overline{[0,\omega_1)}$.
- **(b)** Show that no sequence in $[0,\omega_1)$ converges to $\omega_1$. Deduce that $\omega_1$ has no countable neighborhood base. *(Choice: countable, through [T3](#toolkit-t3)(c).)*
- **(c)** Show that the net $(\alpha)_{\alpha\in[0,\omega_1)}$, indexed by $[0,\omega_1)$ itself, converges to $\omega_1$.

<a id="problem-4-7"></a>

**Problem 4.7 [Transfer: unordered sums] ★★**

For a family $(a_i)_{i\in I}$ of real numbers, form the net of finite partial sums $s_F=\sum_{i\in F}a_i$, indexed by finite $F\subseteq I$ under inclusion. The family is **summable** with sum $s$ if this net converges to $s$.

- **(a)** If all $a_i\ge0$, show that the family is summable exactly when $\sup_F s_F<\infty$, and that the sum is then this supremum.
- **(b)** If the family is summable, show that for each $\varepsilon>0$ only finitely many $|a_i|\ge\varepsilon$. Deduce that only countably many $a_i$ are nonzero. *(Choice: countable, through [T2](#toolkit-t2).)*
- **(c)** *(Harder.)* Show that a real family is summable exactly when $(|a_i|)$ is summable.
- **(d)** Show that $\big((-1)^n/n\big)_{n\in\mathbb N}$ is not summable, although the series $\sum(-1)^n/n$ converges.
- **(e)** If $(a_n)_{n\in\mathbb N}$ is summable with sum $s$, show directly that the ordinary series converges to $s$. (In the language of Chapter 7: the sequence of partial sums is a subnet of the net.)

**Checkpoint.** Nets detect every closure point and every continuous map; sequences do so exactly where neighborhood bases are countable. Unordered sums show that nets indexed by finite sets already occur in analysis. Next, isolate the part of a net that the proofs above actually used.

<a id="exit-4"></a>

**Exit 4 [What the proofs used] ★**

In the proofs of [4.2](#problem-4-2) and [4.3](#problem-4-3), list the sets each net was shown to be eventually in, and check that the proofs used nothing else about the nets; Chapter 5 shows that this record is exactly the information a net carries.

<a id="chapter-5"></a>

# Chapter 5. The information a net carries

## Core proof path

- **[5.4](#problem-5-4)**: Every filter is exactly a tail filter. With [5.1](#problem-5-1), which attaches a tail filter to every net, this is the net–filter correspondence: every later theorem can be stated in either language, and Chapters 6–8 translate freely between them.
- **Three proofs:** none in this chapter. Problems [5.2](#problem-5-2) and [5.3](#problem-5-3) calibrate the correspondence: different nets can have the same filter, and the same limits do not force the same filter. Problem [5.5](#problem-5-5) shows why the filter side is the one that forms a set.

*Question.* Two nets can look different and still "do the same thing". What exactly is the thing they do?

**Definitions.** A **filter** on $X$ is a family $\mathcal F$ of subsets of $X$ that contains $X$, does not contain $\varnothing$, is upward closed (if $B\in\mathcal F$ and $B\subseteq C\subseteq X$ then $C\in\mathcal F$), and is closed under finite intersections. (Elsewhere these are called *proper* filters; note that there are no filters on the empty set.) A **filter base** is a nonempty family of nonempty subsets in which any two members contain a third member in their intersection. The **tail** of a net at $d$ is the set $T_d=\{x_e:e\ge d\}$. The **tail filter** of a net consists of the subsets it is eventually in.

**Examples.** For nonempty $B\subseteq X$, the supersets of $B$ form a filter, the *principal filter* of $B$. On an infinite set, the subsets with finite complement form the **cofinite filter**; on $\mathbb N$ it is also called the *Fréchet filter*.

<a id="problem-5-1"></a>

**Problem 5.1 [Core: bases and tails] ★**

- **(a)** Prove that the supersets of the members of a filter base form a filter, the smallest one containing the base. We say the base *generates* it.
- **(b)** Show that the tails of a net form a filter base that generates its tail filter.

<a id="problem-5-2"></a>

**Problem 5.2 [Application: same filter, different nets] ★**

Compare the sequence $1,1/2,1/3,\ldots$ with the sequence that repeats every term twice.

- **(a)** Show that they have identical tail filters.
- **(b)** For the first sequence, viewed in $\mathbb R$, decide whether each of the following belongs to the tail filter: $(0,1)$; the set $E$ of even-indexed values; and $\mathbb R\setminus E$.

<a id="problem-5-3"></a>

**Problem 5.3 [Application: same limits, different filters] ★**

The constant zero sequence and $x_n=1/n$ both converge to $0$ in $\mathbb R$ and have no other limits.

- **(a)** Show that their tail filters differ.
- **(b)** Explain why "same eventual membership" is a stronger equivalence than "same limits in a fixed topology".

<a id="problem-5-4"></a>

**Problem 5.4 [Core: every filter is exactly a tail filter] ★★**

For a filter $\mathcal F$, use the pairs $(B,b)$ with $B\in\mathcal F$ and $b\in B$. Preorder them by $(B,b)\le(C,c)$ when $C\subseteq B$, and put $x_{(B,b)}=b$.

- **(a)** Prove that this preorder is directed. Is it a partial order?
- **(b)** Compute the tail at $(B,b)$ **as a set**.
- **(c)** Prove that the tail filter of this net is $\mathcal F$.
- **(d)** Conclude that the filters on $X$ are precisely the tail filters of nets in $X$. Do not claim that the representing net is unique.

<a id="problem-5-5"></a>

**Problem 5.5 [Extension: a set's worth of nets] ★★★**

- **(a)** Show that every filter on $X$ is the tail filter of a net whose index set is a subset of $\mathcal P(X)\times X$.
- **(b)** Deduce that the classes of nets with equal tail filters correspond bijectively to the filters on $X$, which form a subset of $\mathcal P(\mathcal P(X))$.
- **(c)** Let $X\ne\varnothing$. For an arbitrary nonempty set $S$, preorder $S$ by declaring $s\le t$ for all $s,t$. Use constant nets indexed this way to show that there is no set containing all nets in $X$.

**Checkpoint.** Filters record exactly the eventual-membership behavior of nets, and no more. Fill in the dictionary rows settled by [5.1](#problem-5-1) and [5.4](#problem-5-4). Refining this information means adding sets to a filter. How could the topology itself be encoded this way?

<a id="exit-5"></a>

**Exit 5 [The neighborhood filter as a tail filter] ★**

For a point $p$ of a space, check that the neighborhoods of $p$ form a filter, write down the net of [5.4](#problem-5-4) whose tail filter it is, and compare that net with the net of [4.2](#problem-4-2)(b) for $A=X$; Chapter 6 makes this filter the basic object.

<a id="chapter-6"></a>

# Chapter 6. Topology in filter language

## Core proof path

- **[6.1](#problem-6-1)**: Neighborhood filters recover the topology, and a net converges exactly when its tail filter does. From here on, convergence can be checked in either language.
- **[6.2](#problem-6-2)**: Pushforward of filters, and continuity as preservation of filter convergence. Every argument that moves a filter along a map (Chapters 7–9) uses it.
- **[6.6](#problem-6-6)**: A filter converges in a product exactly when its coordinate pushforwards do. This is the step in the closed-projection proofs ([7.5](#problem-7-5)) and in Tychonoff's theorem ([9.3](#problem-9-3), [9.4](#problem-9-4)) where the finiteness of basic open sets is spent.
- **[6.7](#problem-6-7)**: Convergence in an initial topology, for filters and for nets. Part (a) is the second half of export E12, on which Part III and the analysis series (weak and weak-* topologies) build.
- **Three proofs:** [6.7](#problem-6-7) proves the universal property of initial topologies with filters (b) and with nets (d), against the traditional proof of [2.1](#problem-2-1)(b).

**Definitions.** The **neighborhood filter** $\mathcal N(p)$ is the family of all neighborhoods of $p$. A filter $\mathcal F$ **converges** to $p$, written $\mathcal F\to p$, if $\mathcal N(p)\subseteq\mathcal F$. For $f:X\to Y$, the **pushforward** of a filter $\mathcal F$ on $X$ is

$$f_*\mathcal F=\{B\subseteq Y:f^{-1}(B)\in\mathcal F\}.$$

**Worked example: three filters at $0$.** On $\mathbb R$, compare three filters that converge to $0$: the neighborhood filter $\mathcal N(0)$, with base the intervals $(-\varepsilon,\varepsilon)$; the punctured filter $\mathcal N^*_{\mathbb R}(0)$ of Problem [6.3](#problem-6-3), with base the sets $(-\varepsilon,\varepsilon)\setminus\{0\}$; and the right-hand filter $\mathcal R$, with base the intervals $(0,\varepsilon)$. Each refines the one before: $\mathcal N(0)\subseteq\mathcal N^*_{\mathbb R}(0)\subseteq\mathcal R$. Push them forward along the sign function $s:\mathbb R\to\mathbb R$, which takes the values $-1$, $0$, $1$ on $x<0$, $x=0$, $x>0$. A set $B$ lies in $s_*\mathcal F$ when $s^{-1}(B)\in\mathcal F$, so $s_*\mathcal N(0)$ consists of the sets containing $\{-1,0,1\}$, $s_*\mathcal N^*_{\mathbb R}(0)$ of the sets containing $\{-1,1\}$, and $s_*\mathcal R$ of the sets containing $1$. Only the last converges, and its limit is $1$: the sign function has a right-hand limit at $0$ but no limit. The three filters at $0$ have the same limits but are different filters (compare [5.3](#problem-5-3)), and the pushforward sees the difference.

<a id="problem-6-1"></a>

**Problem 6.1 [Core: recover the topology] ★**

- **(a)** Verify that $\mathcal N(p)$ is a filter and that it is the smallest filter converging to $p$.
- **(b)** Show that a net converges to $p$ exactly when its tail filter does.
- **(c)** Prove that $U$ is open exactly when $U\in\mathcal N(p)$ for every $p\in U$.
- **(d)** Deduce that the filter convergence relation determines the topology, and that so does the net convergence relation. Contrast this with [4.4](#problem-4-4)(c).

<a id="problem-6-2"></a>

**Problem 6.2 [Core: pushforward and continuity] ★**

- **(a)** Show that $f_*\mathcal F$ is a filter, that $(g\circ f)_*=g_*\circ f_*$, and that pushing forward the tail filter of $(x_d)$ gives the tail filter of $(f(x_d))$.
- **(b)** Prove that $f$ is continuous exactly when $\mathcal F\to p$ implies $f_*\mathcal F\to f(p)$. For the reverse implication, use only the filters $\mathcal N(p)$.

<a id="problem-6-3"></a>

**Problem 6.3 [Transfer: limits in analysis are filter limits] ★★**

Let $E\subseteq X$ and $a\in\overline{E\setminus\{a\}}$. The **punctured neighborhood filter** of $a$ in $E$ is

$$\mathcal N^*_E(a)=\{B\subseteq E:\ B\supseteq (U\cap E)\setminus\{a\}\text{ for some }U\in\mathcal N(a)\}.$$

For $f:E\to Y$, we read "$\lim_{x\to a}f(x)=L$" as $f_*\mathcal N^*_E(a)\to L$.

- **(a)** Show that $\mathcal N^*_E(a)$ is a filter on $E$, and explain why the hypothesis on $a$ is needed.
- **(b)** For $E\subseteq\mathbb R$ and $Y=\mathbb R$, show that this agrees with the $\varepsilon$–$\delta$ definition. Show that one-sided limits, limits as $x\to+\infty$ (take $X=[-\infty,+\infty]$ with its order topology, [1.5](#problem-1-5)), and limits of sequences (take $E=\mathbb N$, $a=+\infty$) are all special cases. Which filter on $\mathbb N$ appears in the last case?
- **(c)** Let $f,g:\mathbb R\to\mathbb R$ with $\lim_{x\to a}g(x)=b$ and $\lim_{y\to b}f(y)=L$. Show that $\lim_{x\to a}f(g(x))=L$ when $g_*\mathcal N^*_{\mathbb R}(a)\supseteq\mathcal N^*_{\mathbb R}(b)$, and say what this condition means concretely. Give an example where the conclusion fails without it.
- **(d)** Let $\mathcal F$ be a filter with a countable base, and let $g:X\to Y$. Show that $g_*\mathcal F\to L$ exactly when $g(x_n)\to L$ for every sequence $(x_n)$ whose tail filter refines $\mathcal F$. *(Choice: countable.)*
- **(e)** Deduce Heine's criterion: if $a$ has a countable neighborhood base, then $\lim_{x\to a}f(x)=L$ exactly when $f(x_n)\to L$ for every sequence in $E\setminus\{a\}$ converging to $a$. *(Choice: countable, through (d).)*

<a id="problem-6-4"></a>

**Problem 6.4 [Core: closure] ★**

For $p\in X$ and $A\subseteq X$, prove that the following are equivalent: (i) $p\in\overline A$; (ii) some filter on $X$ contains $A$ and converges to $p$.

- **(a)** For (i) $\Rightarrow$ (ii), construct a base for (ii) from $A$ and the neighborhoods of $p$: show that the sets $A\cap U$ with $U\in\mathcal N(p)$ form a filter base, and that the filter it generates contains $A$ and converges to $p$.
- **(b)** For (ii) $\Rightarrow$ (i), use that a filter does not contain $\varnothing$, and [1.2](#problem-1-2)(a).

<a id="problem-6-5"></a>

**Problem 6.5 [Core: uniqueness and separation] ★★**

- **(a)** Prove that $X$ is Hausdorff exactly when no filter converges to two different points. For the reverse direction, if distinct $p,q$ cannot be separated, combine their neighborhood filters into a single filter. Translate the result into a statement about nets.
- **(b)** In the indiscrete topology (only $\varnothing$ and $X$ open), find all limits of all filters.
- **(c)** Give an infinite set the cofinite topology (Chapter 1). Recall from [1.6](#problem-1-6)(c) that it is T1 but not Hausdorff, and show that any sequence of distinct points converges to every point.

<a id="problem-6-6"></a>

**Problem 6.6 [Core: product convergence] ★★**

Let $X=\prod_{i\in I}X_i$.

- **(a)** Prove that $\mathcal F\to p$ exactly when $(\pi_i)_*\mathcal F\to p_i$ for all $i$.
- **(b)** Translate this into a statement about nets.
- **(c)** Identify where it matters that basic neighborhoods restrict only *finitely many* coordinates ([2.2](#problem-2-2)(a)).
- **(d)** Then give an example showing that the statement fails for the *box topology* on $\{0,1\}^{\mathbb N}$ (Chapter 2), whose basic opens are all products $\prod U_i$ of open sets.

<a id="problem-6-7"></a>

**Problem 6.7 [Three proofs and Core: initial topologies] ★★**

Let $X$ be a set with maps $f_i:X\to Y_i$ into spaces. Recall from [2.1](#problem-2-1) that the **initial topology** is generated by the sets $f_i^{-1}(V)$ with $V$ open: it is the coarsest topology making every $f_i$ continuous.

- **(a)** *(Export E12, second half.)* **Prove that $\mathcal F\to p$ in the initial topology exactly when $(f_i)_*\mathcal F\to f_i(p)$ for every $i$.** Translate this into nets with [5.1](#problem-5-1), [6.1](#problem-6-1)(b) and [6.2](#problem-6-2)(a): **a net $(x_d)$ converges to $p$ in the initial topology exactly when $(f_i(x_d))$ converges to $f_i(p)$ for every $i$.**
- **(b)** *Filter proof.* Use (a) and [6.2](#problem-6-2) to prove that $g:Z\to X$ is continuous exactly when every $f_i\circ g$ is.
- **(c)** Recall from [2.1](#problem-2-1)(d) that subspaces and products are special cases, and say what (a) gives in each case. (For products it is [6.6](#problem-6-6).)
- **(d)** *Net proof.* Prove (b) a third time with nets, using [4.3](#problem-4-3). Compare all three proofs: [2.1](#problem-2-1)(b) (the traditional proof, by preimages of a subbasis; for products, [2.2](#problem-2-2)(c)), (b) (filters), and (d) (nets). Which one says most directly *why* the theorem is true?

**Checkpoint.** Neighborhoods, continuity, limits from analysis, closure, separation, products and initial topologies can all be read from filters. Fill in the rows for convergence and image nets. Compactness adds a new relation: *clustering*, which is weaker than convergence.

<a id="exit-6"></a>

**Exit 6 [Limits are not enough] ★**

In $\mathbb R$, show that the tail filter of the sequence $0,1,0,1,\dots$ converges to no point, but that it is refined by a filter converging to $0$ and by another converging to $1$; Chapter 7 calls $0$ and $1$ its cluster points.

<a id="chapter-7"></a>

# Chapter 7. Clustering, subnets, and compactness

## Core proof path

- **[7.1](#problem-7-1)**: A cluster point is a point to which some refinement converges. This turns every compactness argument into a search for a refinement.
- **[7.3](#problem-7-3)**: Subnets are refinements: the tail filters of the subnets of a net are exactly the filters refining its tail filter. With [8.6](#problem-8-6), this problem carries the main argument of Part II; it also reconciles the three subnet conventions.
- **[7.4](#problem-7-4)**: Four equivalent forms of compactness: open covers, closed sets with the finite intersection property, cluster points of filters, convergent subnets. Every later compactness proof picks one of these faces.
- **Three proofs:** [7.5](#problem-7-5) (closed projections), [7.7](#problem-7-7) (continuous images), [7.9](#problem-7-9) (classical compactness facts) and [7.10](#problem-7-10) (the unit interval), against the traditional proofs of [3.4](#problem-3-4) and [3.5](#problem-3-5); [7.8](#problem-7-8)(d)–(e) proves the compactness of $[0,\omega_1]$ two ways.

**Definitions.** A net is **frequently in** $B$ if every tail meets $B$; equivalently, it is not eventually in $X\setminus B$. A **cluster point** of a net is a point whose every neighborhood the net is frequently in. A **cluster point** of a filter $\mathcal F$ is a point whose every neighborhood meets every member of $\mathcal F$.

**Subnets.** We use **Kelley's convention**: $(x_{\phi(e)})_{e\in E}$ is a **subnet** of $(x_d)_{d\in D}$ if $E$ is directed, $\phi:E\to D$, and for each $d\in D$ eventually $\phi(e)\ge d$. We do not require $\phi$ to preserve order. Two other conventions are common. *Willard* requires $\phi$ to be order-preserving with cofinal image. *Aarnes and Andenæs* call a net a subnet when its tail filter refines the original tail filter. Problem [7.3](#problem-7-3) shows how these compare.

**Example.** In the discrete two-point space, the sequence $0,1,0,1,\ldots$ is frequently in both singletons but eventually in neither.

<a id="problem-7-1"></a>

**Problem 7.1 [Core: clustering is possible refinement] ★★**

- **(a)** Show that $p$ is a cluster point of a net exactly when it is a cluster point of the net's tail filter.
- **(b)** Prove that $p$ is a cluster point of $\mathcal F$ exactly when $p\in\bigcap_{B\in\mathcal F}\overline B$.
- **(c)** Prove that $p$ is a cluster point of $\mathcal F$ exactly when some filter refining $\mathcal F$ converges to $p$. Build that refinement from the intersections $B\cap U$.

<a id="problem-7-2"></a>

**Problem 7.2 [Core: from frequent visits to a convergent subnet] ★★**

- **(a)** Show that the tail filter of a subnet refines the tail filter of the original net, and that a limit of a subnet is a cluster point of the original net.
- **(b)** Conversely, let $p$ be a cluster point of $(x_d)$. Index a subnet by the triples $(d,U,e)$ with $U$ a neighborhood of $p$, $e\ge d$ and $x_e\in U$. Preorder them by increasing $d$ and shrinking $U$, ignoring $e$, and put $\phi(d,U,e)=e$. Show that this gives a subnet converging to $p$. Does $\phi$ have to preserve order?

**Bridge: a subnet built from a refinement.** Let $x_n=0$ for odd $n$ and $x_n=1$ for even $n$, a sequence in the discrete space $\{0,1\}$. Every tail is $\{0,1\}$, so the tail filter $\mathcal T$ is $\{\{0,1\}\}$, and the principal filter $\mathcal G$ of $\{0\}$ refines it. Index by the triples $(B,d,e)$ with $B\in\mathcal G$, $e\ge d$ and $x_e\in B$. There are two kinds: $(\{0\},d,e)$ with $e\ge d$ and $e$ odd, and $(\{0,1\},d,e)$ with $e\ge d$ arbitrary. Preorder them by shrinking $B$ and increasing $d$, ignoring $e$, and send $(B,d,e)$ to $x_e$. Every index beyond $(\{0\},1,1)$ has $B=\{0\}$, so the new net is eventually $0$, and its tail at $(\{0\},d,e)$ is $\{0\}\cap T_d=\{0\}$. A subsequence would have done here (the odd terms), but the triple construction never looks for one: it uses only that each member of $\mathcal G$ meets each tail. Problem [7.3](#problem-7-3) shows that this is enough for every refinement of every net.

<a id="problem-7-3"></a>

**Problem 7.3 [Core: subnets are refinements] ★★★**

Let $(x_d)_{d\in D}$ have tail filter $\mathcal T$, and let $\mathcal G$ be any filter refining $\mathcal T$.

- **(a)** Show that if $B\in\mathcal G$ and $d\in D$, some $e\ge d$ has $x_e\in B$.
- **(b)** Index by the triples $(B,d,e)$ with $B\in\mathcal G$, $e\ge d$ and $x_e\in B$. Preorder them by shrinking $B$ and increasing $d$, and put $\phi(B,d,e)=e$. Show that this defines a subnet and that its tail at $(B,d,e)$ is exactly $B\cap T_d$.
- **(c)** Conclude that **the tail filters of the subnets of a net are exactly the filters refining its tail filter.**
- **(d)** Recover [7.2](#problem-7-2)(b) as a corollary of (c) and [7.1](#problem-7-1).
- **(e)** Show that every Willard subnet is a Kelley subnet, and every Kelley subnet is an Aarnes–Andenæs subnet. Explain why, up to tail filters, all three conventions produce the same subnets.
- **(f)** A subnet of a sequence need not be a subsequence. Give an example in which $E=\mathbb N$.

<a id="problem-7-4"></a>

**Problem 7.4 [Core: four faces of compactness] ★★**

A family of subsets has the **finite intersection property** (FIP) if every finite subfamily has nonempty intersection; the intersection of the empty subfamily is $X$. Prove that the following are equivalent for a space $X$:

(i) $X$ is compact;

(ii) every family of closed sets with FIP has nonempty total intersection;

(iii) every filter on $X$ has a cluster point;

(iv) every net in $X$ has a convergent subnet.

Along the way, show that the finite intersections of a family with FIP form a filter base.

- **(a)** Prove (i) $\Leftrightarrow$ (ii) by passing to complements.
- **(b)** Prove (ii) $\Leftrightarrow$ (iii). For (ii) $\Rightarrow$ (iii), apply (ii) to the closures of the members of a filter and use [7.1](#problem-7-1)(b). For (iii) $\Rightarrow$ (ii), let a family of closed sets with FIP generate a filter, and show that a cluster point lies in every member of the family.
- **(c)** Prove (iii) $\Leftrightarrow$ (iv), using [5.4](#problem-5-4), [7.1](#problem-7-1)(a) and [7.2](#problem-7-2).

<a id="problem-7-5"></a>

**Problem 7.5 [Three proofs: closed projections] ★★**

Recall that a **closed map** takes closed sets to closed sets (Chapter 2). Let $K$ be compact, $C\subseteq X\times K$ closed, and $p\in\overline{\pi_X(C)}$. We want to show $p\in\pi_X(C)$, so that $\pi_X:X\times K\to X$ is closed.

- **(a)** *Net proof.* Index a net of points of $C$ by the pairs $(U,c)$ with $U$ an open neighborhood of $p$ and $c\in C\cap(U\times K)$. Pass to a convergent subnet in the second coordinate, keeping the *same* indices in the first coordinate, and finish.
- **(b)** *Filter proof.* Show that the sets $C\cap(U\times K)$, for $U\in\mathcal N(p)$, form a filter base. Push the resulting filter forward to $K$, take a cluster point $k$, and show directly that $(p,k)\in\overline C=C$.
- **(c)** *Traditional proof.* Recall the tube lemma ([3.5](#problem-3-5)(a)) and use it to show that $X\setminus\pi_X(C)$ is open.
- **(d)** Compare the three proofs. Which one needed a subnet? Which needed product convergence ([6.6](#problem-6-6))? Where does each one use compactness of $K$: through a finite subcover, a convergent subnet, or a cluster point? Which proof is shortest?

<a id="problem-7-6"></a>

**Problem 7.6 [Extension: closed projections force compactness] ★★★**

(Kuratowski–Mrówka.) Suppose that $\pi_X:X\times K\to X$ is closed for **every** space $X$. Prove that $K$ is compact. Given a filter $\mathcal F$ on $K$, let $X=K\cup\{\infty\}$ for a new point $\infty$, and declare open every subset of $K$ and every set $B\cup\{\infty\}$ with $B\in\mathcal F$.

- **(a)** Check that this is a topology and that $\infty\in\overline K$.
- **(b)** Let $\Delta=\{(k,k):k\in K\}\subseteq X\times K$. Show that $\infty\in\pi_X(\overline\Delta)$, and deduce that $\mathcal F$ has a cluster point.
- **(c)** Explain why it is natural to phrase this proof with a filter rather than with a net.

<a id="problem-7-7"></a>

**Problem 7.7 [Three proofs: continuous images] ★★**

Let $f:X\to Y$ be a continuous surjection with $X$ compact. You proved in [3.4](#problem-3-4)(a) that $Y$ is compact using covers.

- **(a)** *Filter proof.* Prove it with [7.4](#problem-7-4)(iii): for a filter $\mathcal G$ on $Y$, show that the sets $f^{-1}(B)$ with $B\in\mathcal G$ form a filter base on $X$, and push a cluster point forward.
- **(b)** *Net proof.* Prove it with [7.4](#problem-7-4)(iv): lift a net in $Y$ to a net in $X$, take a convergent subnet, and push it forward. *(Choice: a choice function, picking a preimage of each term.)*
- **(c)** The net proof had to choose a preimage of each term. Where did the filter proof avoid this, and why could it?

<a id="problem-7-8"></a>

**Problem 7.8 [Transfer: sequentially compact but not compact] ★★★**

Recall from Chapter 3 that a space is *sequentially compact* if every sequence has a convergent subsequence. Use the order topologies from [1.5](#problem-1-5).

- **(a)** Show that every sequence in $[0,\omega_1)$ has a nondecreasing subsequence.
- **(b)** Show that a nondecreasing sequence in $[0,\omega_1)$ converges to its supremum. Deduce that $[0,\omega_1)$ is sequentially compact. *(Choice: countable, through [T3](#toolkit-t3)(c).)*
- **(c)** Show that $[0,\omega_1)$ is not compact.
- **(d)** *Traditional proof.* Show that $[0,\omega_1]$ is compact, using open covers.
- **(e)** *Filter proof.* Prove (d) again with [7.4](#problem-7-4)(iii). For a filter $\mathcal F$ on $[0,\omega_1]$, let $c$ be the least $\alpha$ such that $[0,\alpha]$ meets every member of $\mathcal F$, and show that $c$ is a cluster point. Compare with (d).
- **(f)** In filter language: show that the tails $[\alpha,\omega_1)$ generate a filter on $[0,\omega_1)$ with no cluster point. Show that no sequence has a tail filter refining it. Explain why sequences cannot detect this failure of compactness. *(Choice: countable, through [T3](#toolkit-t3)(c).)*

<a id="problem-7-9"></a>

**Problem 7.9 [Three proofs: classical compactness facts] ★★**

Problem [3.4](#problem-3-4) gave traditional proofs of (a)–(d) below: (a) and (b) in [3.4](#problem-3-4)(a), and (c) and (d) in [3.4](#problem-3-4)(c). For each of (a), (b) and (c), give a **net proof** using [7.4](#problem-7-4)(iv) and a **filter proof** using [7.4](#problem-7-4)(iii).

- **(a)** A closed subset of a compact space is compact.
- **(b)** A compact subset of a Hausdorff space is closed.
- **(c)** A continuous map from a compact space to a Hausdorff space is closed. Recall the traditional proof as well ([3.4](#problem-3-4)(c)), which combines parts of [3.4](#problem-3-4)(a).
- **(d)** Deduce again that a continuous bijection from a compact space onto a Hausdorff space is a homeomorphism.
- **(e)** The traditional proofs use the Hausdorff property through *disjoint neighborhoods*; the net and filter proofs use it through *unique limits* ([6.5](#problem-6-5)). In (c), the net proof needs a net in $C$ whose image tends to a given point. Can you build one without choosing preimages? (Compare [4.2](#problem-4-2).)

<a id="problem-7-10"></a>

**Problem 7.10 [Three proofs: the unit interval] ★★**

Each proof below uses the completeness of $\mathbb R$ through one supremum or infimum.

- **(a)** *Traditional proof.* Reread [3.5](#problem-3-5)(c): for an open cover of $[0,1]$, $s$ is the supremum of the $x\in[0,1]$ such that $[0,x]$ is covered by finitely many members, and one shows that $s=1$ and that $[0,1]$ itself is finitely covered.
- **(b)** *Filter proof.* For a filter $\mathcal F$ on $[0,1]$, let $c$ be the infimum of the $x$ such that $[0,x]$ meets every member of $\mathcal F$. Show that $c$ is a cluster point of $\mathcal F$.
- **(c)** *Net proof.* For a net $(x_d)$ in $[0,1]$, let $c=\inf_d\sup T_d$, the **lim sup** of the net. Show that $c$ is a cluster point of the net.
- **(d)** Compare these three proofs with each other, and with [7.8](#problem-7-8)(d)–(e). Why does the Bolzano–Weierstrass theorem (every sequence in $[0,1]$ has a convergent subsequence) not give compactness directly, without a further metric argument?

**Checkpoint.** Compactness means that every filter has a cluster point, and a refinement can turn a cluster point into a limit. Fill in the rows for "frequently in", "cluster point" and "subnet". What happens to a filter that admits no strict refinement?

<a id="exit-7"></a>

**Exit 7 [Filters on two points] ★**

Find all filters on the two-point set $\{0,1\}$, mark those that admit no strict refinement, and find the limits of each in the discrete topology; Chapter 8 calls the marked filters ultrafilters and shows that on an infinite set they need not be principal.

<a id="chapter-8"></a>

# Chapter 8. Ultrafilters and universal nets

## Core proof path

- **[8.1](#problem-8-1)**: The dichotomy: an ultrafilter contains each set or its complement.
- **[8.2](#problem-8-2)**: Pushforwards of ultrafilters are ultrafilters, universal nets are the nets with ultrafilter tails, and cluster points of ultrafilters are limits.
- **[8.3](#problem-8-3)**: The ultrafilter lemma, from Zorn's lemma. Every use of maximality in Chapters 8–9 goes through it.
- **[8.5](#problem-8-5)**: A space is compact exactly when every ultrafilter converges. This is the form of compactness used in Tychonoff's theorem ([9.3](#problem-9-3)) and for $\beta D$ ([9.7](#problem-9-7)).
- **[8.6](#problem-8-6)**: Every net has a universal subnet, proved by passing through ultrafilters. With [7.3](#problem-7-3), this carries the main argument of Part II.
- **Two proofs:** [8.2](#problem-8-2)(c) proves that a cluster point of an ultrafilter is a limit twice, by refinement and by the dichotomy; [8.6](#problem-8-6)(c) asks what a proof with nets alone would need.

**Definitions.** An **ultrafilter** is a filter with no strict refinement. A net is an **ultranet** (or **universal net**) if for every $B\subseteq X$ it is eventually in $B$ or eventually in $X\setminus B$. The **principal ultrafilter at** $x$ consists of all subsets containing $x$.

<a id="problem-8-1"></a>

**Problem 8.1 [Core: the dichotomy] ★**

- **(a)** Prove that a filter $\mathcal U$ is an ultrafilter exactly when, for every $B\subseteq X$, it contains exactly one of $B$ and $X\setminus B$. When a set $B$ is missing from a filter, determine when adding it generates a refinement.
- **(b)** Prove that principal ultrafilters are ultrafilters, and that an ultrafilter containing a finite set is principal.

<a id="problem-8-2"></a>

**Problem 8.2 [Core: pushforwards, ultranets, and limits] ★★**

- **(a)** Prove that the pushforward of an ultrafilter is an ultrafilter.
- **(b)** Show that a net is an ultranet exactly when its tail filter is an ultrafilter.
- **(c)** Show that every cluster point of an ultrafilter is a limit, in two ways: by refinement ([7.1](#problem-7-1)), and by the dichotomy. Translate this into a statement about ultranets.

<a id="problem-8-3"></a>

**Problem 8.3 [Core: the ultrafilter lemma] ★★**

- **(a)** Apply Zorn's lemma to the filters refining a given filter $\mathcal F$, and conclude that $\mathcal F$ is contained in an ultrafilter. Verify the chain condition, including for the empty chain. *(Choice: Zorn.)*
- **(b)** Deduce that every infinite set carries an ultrafilter containing its cofinite filter, and that no such ultrafilter is principal.

<a id="problem-8-4"></a>

**Problem 8.4 [Core: ultrafilters see everything] ★★**

Let $\mathcal F$ be a filter on $X$.

- **(a)** If $B\notin\mathcal F$, show that $\mathcal F\cup\{X\setminus B\}$ is contained in a filter.
- **(b)** Show that $\mathcal F$ is the intersection of all ultrafilters containing it. *(Choice: Zorn, through [8.3](#problem-8-3); also in (c)–(e).)*
- **(c)** Show that $\mathcal F\to p$ exactly when every ultrafilter containing $\mathcal F$ converges to $p$.
- **(d)** Show that $p$ is a cluster point of $\mathcal F$ exactly when some ultrafilter containing $\mathcal F$ converges to $p$.
- **(e)** Deduce that knowing which *ultrafilters* converge to which points determines the topology.

<a id="problem-8-5"></a>

**Problem 8.5 [Core: compactness via ultrafilters] ★**

Show that $X$ is compact exactly when every ultrafilter on $X$ converges.

- **(a)** Use [7.4](#problem-7-4) and [8.2](#problem-8-2) in one direction.
- **(b)** For the other, extend an arbitrary filter to an ultrafilter and check that its limit is a cluster point of the original filter. *(Choice: Zorn, through [8.3](#problem-8-3).)*

**Bridge: why universal subnets cannot be subsequences.** Consider the sequence $x_n=n$ in $\mathbb N$. Its tail filter is the Fréchet filter, so by [8.3](#problem-8-3)(b) some nonprincipal ultrafilter $\mathcal U$ refines it. By [7.3](#problem-7-3) some subnet has tail filter exactly $\mathcal U$, and by [8.2](#problem-8-2)(b) that subnet is universal. No subsequence $(x_{n_k})$ is universal: let $B=\{n_k:k\text{ even}\}$; the subsequence is in $B$ for every even $k$ and outside $B$ for every odd $k$, so it is eventually in neither $B$ nor $\mathbb N\setminus B$. A universal subnet therefore has to be indexed by something larger than $\mathbb N$, and the index set that [7.3](#problem-7-3) supplies is built from the members of $\mathcal U$. Problem [8.6](#problem-8-6) runs this argument for an arbitrary net.

<a id="problem-8-6"></a>

**Problem 8.6 [Core: every net has a universal subnet] ★★★**

- **(a)** Using [8.3](#problem-8-3), [7.3](#problem-7-3) and [8.2](#problem-8-2), prove that every net has a universal subnet. *(Choice: Zorn, through [8.3](#problem-8-3).)*
- **(b)** Deduce that $X$ is compact exactly when every universal net in $X$ converges.
- **(c)** Try to prove (a) using nets alone, without mentioning filters. Where does the attempt stall? What does this tell you about the relationship between the two languages?

<a id="problem-8-7"></a>

**Problem 8.7 [Transfer: ultrafilters as two-valued measures] ★★**

Call $\mu:\mathcal P(X)\to\{0,1\}$ a *two-valued measure* if $\mu(X)=1$ and $\mu(A\cup B)=\mu(A)+\mu(B)$ whenever $A\cap B=\varnothing$.

- **(a)** Show that $\mathcal U\mapsto\mu_{\mathcal U}$, with $\mu_{\mathcal U}(A)=1$ exactly when $A\in\mathcal U$, is a bijection from ultrafilters on $X$ to two-valued measures on $X$.
- **(b)** Which measures correspond to principal ultrafilters? Show that a nonprincipal ultrafilter on $\mathbb N$ gives a measure that is not countably additive.

<a id="problem-8-8"></a>

**Problem 8.8 [Transfer: ultralimits] ★★★**

Let $\mathcal U$ be a nonprincipal ultrafilter on $\mathbb N$ ([8.3](#problem-8-3)(b)), and let $x=(x_n)$ be a real sequence. Say that $L$ is the **$\mathcal U$-limit** of $x$, written $\lim_{\mathcal U}x_n=L$, if $\{n:|x_n-L|<\varepsilon\}\in\mathcal U$ for every $\varepsilon>0$; equivalently, $x_*\mathcal U\to L$.

- **(a)** Show that every bounded sequence has exactly one $\mathcal U$-limit.
- **(b)** Show that if $x_n\to L$ in the usual sense, then $\lim_{\mathcal U}x_n=L$.
- **(c)** Show that $\lim_{\mathcal U}$ is linear, multiplicative and order-preserving on bounded sequences.
- **(d)** Compute $\lim_{\mathcal U}(-1)^n$ in terms of $\mathcal U$. Is $\lim_{\mathcal U}$ invariant under the shift $x_n\mapsto x_{n+1}$?
- **(e)** *(Harder.)* For a bounded sequence $x$, show that $c$ is the limit of some subsequence of $x$ exactly when $c=\lim_{\mathcal U}x_n$ for some nonprincipal ultrafilter $\mathcal U$. *(Choice: Zorn, through [8.3](#problem-8-3).)*

**Checkpoint.** Ultrafilters turn compactness from a statement about the *existence* of cluster points into a statement about *limits*. Fill in the rows for universal nets. Note how [8.6](#problem-8-6) had to borrow from filters. The two sections of Chapter 9 use ultrafilters in two different ways.

<a id="exit-8"></a>

**Exit 8 [A product of two compact spaces, by ultrafilters] ★**

Using [8.5](#problem-8-5) and [6.6](#problem-6-6), prove again that $X\times K$ is compact when $X$ and $K$ are compact, without the tube lemma; Problem [9.3](#problem-9-3) runs the same argument for arbitrary products.

<a id="chapter-9"></a>

# Chapter 9. Tychonoff's theorem and ultrafilters as points

## Core proof path

- **[9.3](#problem-9-3)**: Tychonoff's theorem by ultrafilters: push one ultrafilter to every coordinate and use [6.6](#problem-6-6). This is export E11 (with [9.1](#problem-9-1)–[9.4](#problem-9-4) as the full set of proofs); Chapters 12, 14 and 15 and the analysis series use it.
- **[9.6](#problem-9-6)**: The hats $\widehat A$ form a basis of clopen sets for a Hausdorff topology on the set $\beta D$ of ultrafilters, and $D$ sits inside as a dense subspace.
- **[9.7](#problem-9-7)**: $\beta D$ is compact, with no appeal to Tychonoff's theorem: an ultrafilter of ultrafilters converges.
- **[9.9](#problem-9-9)**: The extension property: $\beta D$ is the Stone–Čech compactification of the discrete space $D$. Chapter 15 generalizes this to Tychonoff spaces and compares the two constructions (15.3).
- **Four proofs:** Tychonoff's theorem, [9.1](#problem-9-1)–[9.4](#problem-9-4), compared in [9.4](#problem-9-4)(b). **Two proofs:** the compactness of $\beta D$, by ultrafilters ([9.7](#problem-9-7)) and inside a cube ([9.8](#problem-9-8)); the uniqueness of extensions, by density ([9.9](#problem-9-9)(c)) and by nets ([9.9](#problem-9-9)(e)).

<a id="section-9a"></a>

## 9A. Products of compact spaces

Tychonoff's theorem is the clearest test of the thesis, so we prove it four ways: two traditional proofs ([9.1](#problem-9-1) for finite products and [9.2](#problem-9-2) in general), then one with filters ([9.3](#problem-9-3)) and one with nets ([9.4](#problem-9-4)). Do them in order, so that you meet the hard way first.

<a id="problem-9-1"></a>

**Problem 9.1 [Four proofs (I): the tube lemma] ★**

The first traditional proof was given in Part I, as [3.5](#problem-3-5)(b); this problem recalls it and asks what it cannot do.

- **(a)** Recall from [3.5](#problem-3-5)(b) how the tube lemma ([3.5](#problem-3-5)(a)) proves that $X\times K$ is compact when $X$ and $K$ are compact.
- **(b)** Recall the induction in [3.5](#problem-3-5)(b) that extends this to every finite product of compact spaces.
- **(c)** Explain why this argument cannot be extended to infinite products, even countable ones. What is missing?

<a id="problem-9-2"></a>

**Problem 9.2 [Four proofs (II): Alexander's subbase lemma] ★★★**

Recall from [1.1](#problem-1-1)(b) that a **subbasis** (also called a *subbase*) for a topology is a family of open sets whose finite intersections form a basis.

- **(a)** Prove **Alexander's subbase lemma**: if $\mathcal S$ is a subbasis and every cover of $X$ by members of $\mathcal S$ has a finite subcover, then $X$ is compact. If $X$ is not compact, use Zorn's lemma to find a maximal open cover with no finite subcover, and show that its members from $\mathcal S$ already cover $X$. *(Choice: Zorn.)*
- **(b)** Deduce Tychonoff's theorem by taking the cylinders $\pi_i^{-1}(U)$ as the subbasis. *(Choice: a choice function, one point in each factor.)*
- **(c)** Locate every use of choice in (a) and (b).

<a id="problem-9-3"></a>

**Problem 9.3 [Core and Four proofs (III): ultrafilters] ★★**

*(Export E11.)* Let $(X_i)_{i\in I}$ be any family of compact spaces. **Show that $\prod_iX_i$ is compact** by starting with **one** ultrafilter on the product.

- **(a)** Push the ultrafilter to each coordinate, choose a limit in each factor, and apply [6.6](#problem-6-6) and [8.5](#problem-8-5). *(Choice: Zorn, through [8.5](#problem-8-5); and a choice function, one limit in each factor.)*
- **(b)** Deal with empty products and with products that are empty spaces.
- **(c)** In what sense does the Hausdorff case remove the need to choose coordinate limits once the ultrafilter is given?

<a id="problem-9-4"></a>

**Problem 9.4 [Four proofs (IV): universal nets] ★★**

- **(a)** Prove the theorem again using [8.6](#problem-8-6) and [7.4](#problem-7-4)(iv): show that every net in the product has a convergent subnet. Where did ultrafilters enter this proof? *(Choice: Zorn, through [8.6](#problem-8-6); and a choice function, one limit in each factor.)*
- **(b)** Compare all four proofs ([9.1](#problem-9-1)–[9.4](#problem-9-4)). For each one, say where the maximality principle (Zorn's lemma or the ultrafilter lemma) is used, where coordinates are chosen, and where the finiteness of basic neighborhoods ([6.6](#problem-6-6)) or of subbasic intersections is used. In what sense is [9.3](#problem-9-3) "Alexander's lemma with the Zorn step moved into [8.3](#problem-8-3)"?

<a id="problem-9-5"></a>

**Problem 9.5 [Extension: Tychonoff implies choice] ★★★**

(Kelley, 1950.) Assume Tychonoff's theorem, but do not use the axiom of choice anywhere else. Let $(X_i)_{i\in I}$ be nonempty sets. Let $Y_i=X_i\cup\{\star_i\}$ for a point $\star_i\notin X_i$ (for instance $\star_i=X_i$ itself), with open sets $\varnothing$, $\{\star_i\}$ and $Y_i$.

- **(a)** Show that each $Y_i$ is compact, that $X_i$ is closed in $Y_i$, and that $\prod_iY_i$ is nonempty without using choice.
- **(b)** Show that the closed sets $\pi_i^{-1}(X_i)$ have FIP, and deduce that $\prod_iX_i\neq\varnothing$.

<a id="section-9b"></a>

## 9B. Ultrafilters as points

**Definitions.** Recall bases ([1.1](#problem-1-1)), dense sets (Chapter 1) and embeddings (Chapter 2). By the basis criterion [1.1](#problem-1-1)(a), a family covering the space, in which the intersection of any two members is a union of members, is a basis for the topology of all such unions. A set is **clopen** if it is both open and closed.

For a set $D$ with the discrete topology, let $\beta D$ be the set of all ultrafilters on $D$ and put

$$\widehat A=\{\mathcal U\in\beta D:A\in\mathcal U\}\qquad(A\subseteq D).$$

A **Stone–Čech compactification** of a space $X$ is a compact Hausdorff space $\beta X$ with a continuous map $\iota:X\to\beta X$ such that every continuous $f:X\to K$ into a compact Hausdorff space factors as $f=\bar f\circ\iota$ for exactly one continuous $\bar f:\beta X\to K$.

<a id="problem-9-6"></a>

**Problem 9.6 [Core: topology and the original points] ★**

- **(a)** Prove that $\widehat A\cap\widehat B=\widehat{A\cap B}$, $\beta D\setminus\widehat A=\widehat{D\setminus A}$, $\widehat D=\beta D$ and $\widehat\varnothing=\varnothing$.
- **(b)** Deduce that the hats form a basis of clopen sets for a topology on $\beta D$, and that $\beta D$ is Hausdorff.
- **(c)** Show that $\iota:D\to\beta D$, sending $d$ to the principal ultrafilter at $d$, is a dense embedding.

<a id="problem-9-7"></a>

**Problem 9.7 [Core: an ultrafilter of ultrafilters] ★★**

Given an ultrafilter $\mathcal W$ on $\beta D$, let $\mathcal U=\{A\subseteq D:\widehat A\in\mathcal W\}$.

- **(a)** Show that $\mathcal U$ is an ultrafilter on $D$ and that $\mathcal W\to\mathcal U$ in $\beta D$.
- **(b)** Deduce that $\beta D$ is compact. Did you use Tychonoff's theorem? *(Choice: Zorn, through [8.5](#problem-8-5).)*

<a id="problem-9-8"></a>

**Problem 9.8 [Two proofs: $\beta D$ inside a cube] ★★★**

Send each $\mathcal U\in\beta D$ to its indicator $\chi_{\mathcal U}\in\{0,1\}^{\mathcal P(D)}$, where $\chi_{\mathcal U}(A)=1$ exactly when $A\in\mathcal U$.

- **(a)** Show that this map is an embedding.
- **(b)** Show that its image consists of the $\chi$ satisfying $\chi(D)=1$, $\chi(A\cap B)=\chi(A)\chi(B)$ and $\chi(D\setminus A)=1-\chi(A)$ for all $A,B$. Deduce that the image is closed.
- **(c)** Deduce the compactness of $\beta D$ from Tychonoff's theorem, and compare with [9.7](#problem-9-7). Note that the cube is the space of Problem [4.1](#problem-4-1) with $I=\mathcal P(D)$. *(Choice: Zorn, through [9.3](#problem-9-3).)*

<a id="problem-9-9"></a>

**Problem 9.9 [Core: the extension property] ★★**

Let $f:D\to K$ be any map into a compact Hausdorff space; it is automatically continuous. Define $\bar f(\mathcal U)$ to be the limit of $f_*\mathcal U$.

- **(a)** Explain why this limit exists and is unique.
- **(b)** Using [3.4](#problem-3-4)(b) and the hats $\widehat{f^{-1}(O)}$, show that $\bar f$ is continuous.
- **(c)** Show that $\bar f\circ\iota=f$, and that $\bar f$ is the only continuous map with this property.
- **(d)** Conclude that $(\beta D,\iota)$ is a Stone–Čech compactification of $D$.
- **(e)** Reprove the uniqueness in (c) with nets: show that every point of $\beta D$ is the limit of a net of principal ultrafilters, and use [4.3](#problem-4-3) and [6.5](#problem-6-5). Compare this with the traditional density argument in (c).

<a id="problem-9-10"></a>

**Problem 9.10 [Transfer: compact but not sequentially compact] ★★**

Write $e_n$ for the principal ultrafilter at $n\in\mathbb N$.

- **(a)** Show that the sequence $(e_n)$ in $\beta\mathbb N$ has no convergent subsequence.
- **(b)** Explain why $(e_n)$ nevertheless has a convergent subnet, and why its limit cannot be any $e_m$. Compare with [7.8](#problem-7-8): sequential compactness and compactness are independent of each other. *(Choice: Zorn, through [9.7](#problem-9-7).)*

<a id="problem-9-11"></a>

**Problem 9.11 [Transfer: ultralimits as extensions] ★★★**

- **(a)** For a bounded sequence $x:\mathbb N\to[-M,M]$ and $\mathcal U\in\beta\mathbb N$, show that $\bar x(\mathcal U)=\lim_{\mathcal U}x_n$ when $\mathcal U$ is nonprincipal, in the notation of [8.8](#problem-8-8) and [9.9](#problem-9-9).
- **(b)** *(Harder.)* Show that $x\mapsto\bar x$ is a bijection from bounded real sequences to continuous real functions on $\beta\mathbb N$ that preserves sums and products.

**Checkpoint.** You have used filters in three distinct roles: to encode what nets eventually do, to characterize compactness, and to construct the points of a compact space. The last chapter shows that filters also reach beyond topology.

<a id="exit-9"></a>

**Exit 9 [Three roles of filters] ★**

For each of the three roles of filters named in the Checkpoint, name the first problem of Chapters 5–9 in which filters play that role, and say what new role Chapter 10 gives them.

<a id="chapter-10"></a>

# Chapter 10. Beyond topology

## Core proof path

- **[10.1](#problem-10-1)**: Cauchy filters and Cauchy nets, and the fact that a Cauchy filter converges to each of its cluster points.
- **[10.2](#problem-10-2)**: Completeness can be tested with sequences, filters or nets. Chapter 16 extends [10.1](#problem-10-1)–[10.2](#problem-10-2) to uniform spaces.
- **[10.4](#problem-10-4)**: Every convergence of filters determines a topology, and a convergence is topological exactly when it is the convergence of that topology.
- **Three proofs:** none new. Section [10B](#section-10b) collects the multiple proofs of Part II into one ledger ([10.7](#problem-10-7)).

<a id="section-10a"></a>

## 10A. Cauchy filters, Riemann sums, and convergence spaces

**Definitions.** Recall from Chapter 3 that in a metric space $(X,\rho)$ the *diameter* of a nonempty set $B$ is $\sup\{\rho(x,y):x,y\in B\}$. A filter is **Cauchy** if it contains sets of arbitrarily small diameter. A net is **Cauchy** if for each $\varepsilon>0$ there is a $d_0$ with $\rho(x_d,x_e)<\varepsilon$ for all $d,e\ge d_0$.

<a id="problem-10-1"></a>

**Problem 10.1 [Core: Cauchy filters] ★**

- **(a)** Show that a net is Cauchy exactly when its tail filter is.
- **(b)** Show that every convergent filter is Cauchy.
- **(c)** Show that a Cauchy filter with a cluster point $p$ converges to $p$.

<a id="problem-10-2"></a>

**Problem 10.2 [Core: completeness] ★★**

Prove that the following are equivalent for a metric space: every Cauchy sequence converges; every Cauchy filter converges; every Cauchy net converges.

- **(a)** Show that convergence of Cauchy filters implies convergence of Cauchy nets, and that convergence of Cauchy nets implies convergence of Cauchy sequences, using [10.1](#problem-10-1)(a) and [6.1](#problem-6-1)(b).
- **(b)** Suppose every Cauchy sequence converges, and let $\mathcal F$ be a Cauchy filter. Pick members $B_n\in\mathcal F$ of diameter less than $1/n$, replace $B_n$ by $B_1\cap\dots\cap B_n$, and pick $x_n\in B_n$. Show that $(x_n)$ is Cauchy, that its limit is a cluster point of $\mathcal F$, and conclude with [10.1](#problem-10-1)(c).
- **(c)** Where do you use choice? *(Choice: countable.)*

<a id="problem-10-3"></a>

**Problem 10.3 [Transfer: Riemann sums as a net] ★★**

Let $f:[a,b]\to\mathbb R$ be continuous. A *tagged partition* $P$ consists of points $a=t_0<t_1<\dots<t_n=b$ and tags $s_k\in[t_{k-1},t_k]$, with *Riemann sum* $S(P)=\sum_kf(s_k)(t_k-t_{k-1})$ and *mesh* $\max_k(t_k-t_{k-1})$.

- **(a)** Preorder tagged partitions by $P\le Q$ when every point of $P$ is a point of $Q$, ignoring tags. Show that this preorder is directed but not a partial order.
- **(b)** Show that the net $(S(P))$ is Cauchy, and deduce from [10.2](#problem-10-2) that it converges. This limit is the Riemann integral.
- **(c)** Preorder tagged partitions instead by $P\le' Q$ when $\operatorname{mesh}(Q)\le\operatorname{mesh}(P)$. Show that this is also directed, and that the resulting net of Riemann sums converges to the same limit.

**Convergence spaces.** A **convergence** on a set $X$ is a relation $\mathcal F\to p$ between filters on $X$ and points of $X$ such that (i) the principal ultrafilter at $p$ converges to $p$, and (ii) if $\mathcal F\to p$ and $\mathcal G$ refines $\mathcal F$, then $\mathcal G\to p$. A convergence is **topological** if it is the filter convergence of some topology.

<a id="problem-10-4"></a>

**Problem 10.4 [Core: from convergence to topology] ★★**

Given a convergence, call $U\subseteq X$ *open* if $U\in\mathcal F$ whenever $\mathcal F\to p$ for some $p\in U$.

- **(a)** Show that the convergence of a topology satisfies (i) and (ii), and also (iii): if $\mathcal F\to p$ and $\mathcal G\to p$, then $\mathcal F\cap\mathcal G\to p$.
- **(b)** Show that the open sets of a convergence form a topology $\tau$, and that $\mathcal F\to p$ implies $\mathcal F\to p$ in $\tau$.
- **(c)** Show that a convergence is topological exactly when it coincides with the convergence of $\tau$, and that $\tau$ is then the only topology producing it. Compare with [4.4](#problem-4-4) and [6.1](#problem-6-1).

**Background: null sets.** Problem [10.5](#problem-10-5) needs only the following, which Analysis Book I develops into Lebesgue measure. A set $N\subseteq[0,1]$ is *null* if for every $\varepsilon>0$ it is covered by countably many intervals of total length less than $\varepsilon$. A sequence of functions on $[0,1]$ converges *almost everywhere* to $f$ if it converges to $f$ at every point outside some null set. In (c), "measurable" may be read with Lebesgue's definition, but the argument works for any set of functions $[0,1]\to\mathbb R$ that contains the indicator functions of intervals and the zero function.

<a id="problem-10-5"></a>

**Problem 10.5 [Extension: almost-everywhere convergence is not topological] ★★★**

This problem uses Lebesgue measure on $[0,1]$, through null sets as described above.

- **(a)** In any topological space, show that if every subsequence of $(x_n)$ has a further subsequence converging to $x$, then $x_n\to x$.
- **(b)** List the intervals $[k2^{-m},(k+1)2^{-m}]$, for $m\ge0$ and $0\le k<2^m$, in order of $m$ and then $k$, and let $f_n$ be the indicator of the $n$th interval (the "typewriter" sequence). Show that $(f_n(t))$ converges for no $t\in[0,1]$, but that every subsequence of $(f_n)$ has a further subsequence converging to $0$ almost everywhere.
- **(c)** Conclude that there is no topology on the set of measurable functions $[0,1]\to\mathbb R$ whose convergent sequences are exactly the almost-everywhere convergent ones.

**Checkpoint.** Cauchy filters replace Cauchy sequences, Riemann integrals are net limits, and filter convergence makes sense even when no topology produces it. Fill in the last dictionary row.

<a id="section-10b"></a>

## 10B. What each language is for

<a id="problem-10-6"></a>

**Problem 10.6 [The dictionary] ★**

- **(a)** Complete the dictionary from "[Why nets and filters](#why-nets-and-filters)". For each row, cite the problem that settles it.
- **(b)** Which rows are not just translations? (Look at subnets and universal nets.)

<a id="problem-10-7"></a>

**Problem 10.7 [The proof ledger] ★★**

- **(a)** For each theorem in the "three proofs" table of "[Why nets and filters](#why-nets-and-filters)", and for each proof you gave of it, record which of the following it needed:
  1. a choice of points (a choice function, or picking preimages or witnesses);
  2. Zorn's lemma or the ultrafilter lemma;
  3. a subnet;
  4. product convergence ([6.6](#problem-6-6)), or a product theorem;
  5. the Hausdorff property, and in which form: disjoint neighborhoods or unique limits.
- **(b)** In each row, which proof was shortest? Is there a row where the traditional proof is clearly the best? Is there a row where the net proof is clearly the best?

<a id="problem-10-8"></a>

**Problem 10.8 [Nets are not redundant] ★★**

Revisit [5.4](#problem-5-4). The net constructed there is canonical but unnatural: it is just the filter again, wearing indices. Using examples from this part and your ledger from [10.7](#problem-10-7), write a paragraph on the questions below. Consider at least [4.2](#problem-4-2), [4.7](#problem-4-7), [5.5](#problem-5-5), [7.3](#problem-7-3), [7.5](#problem-7-5), [7.6](#problem-7-6), [7.10](#problem-7-10), [8.6](#problem-8-6), [9.2](#problem-9-2), [9.7](#problem-9-7) and [10.4](#problem-10-4).

- **(a)** When are nets the better working tool?
- **(b)** When is the traditional open-cover proof best?
- **(c)** Why are filters nevertheless the underlying structure?

<a id="exit-10"></a>

**Exit 10 [Cauchy filters without diameters] ★**

For a metric space $(X,\rho)$, call $B\subseteq X$ *$\varepsilon$-small* if $B\times B\subseteq\{(x,y):\rho(x,y)<\varepsilon\}$, and show that a filter is Cauchy ([10.1](#problem-10-1)) exactly when it contains an $\varepsilon$-small set for every $\varepsilon>0$; this is the form in which Chapter 16 defines Cauchy filters in uniform spaces, with the sets $\{\rho<\varepsilon\}$ replaced by entourages.
