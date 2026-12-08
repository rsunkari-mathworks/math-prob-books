<a id="chapter-0"></a>

# Opening toolkit. Sets, choice, and well-ordering

**Starting point.** This volume assumes proofs, sets and functions, real analysis ($\varepsilon$–$\delta$ arguments and the completeness of $\mathbb R$), metric spaces and elementary linear algebra. We work in ordinary set theory with the axiom of choice, which we take as an axiom in the two equivalent forms stated below. Part II compares proofs by what they need, so **every use of choice is flagged** by a tag such as *(Choice: countable.)*, naming the form used:

- **countable choice**: every sequence $A_1,A_2,\dots$ of nonempty sets has a choice function $n\mapsto a_n\in A_n$;
- **dependent choice**: if $R$ is a relation on a nonempty set $S$ and every $x\in S$ has some $y$ with $x\,R\,y$, then for every $x_1\in S$ there is a sequence $(x_n)$ with $x_n\,R\,x_{n+1}$ for all $n$;
- **Zorn** or **well-ordering**: the two theorems below.

Countable and dependent choice follow from either theorem below. We name them separately because many arguments need no more.

**Definitions.** A **partial order** on a set $P$ is a reflexive, transitive and antisymmetric relation $\le$; it is **total** if any two elements are comparable. A **chain** is a totally ordered subset of $P$; the empty set is a chain. An **upper bound** of $S\subseteq P$ is a $u\in P$ with $s\le u$ for all $s\in S$, and it is a **strict upper bound** if $s<u$ for all $s\in S$. A **supremum** of $S$ is a least upper bound. An element $m$ is **maximal** if no $x$ satisfies $x>m$. A **well-order** is a total order in which every nonempty subset has a least element. A set $A$ is **countable** if there is an injection $A\to\mathbb N$, so finite sets are countable; Toolkit problem [T2](#toolkit-t2)(b) shows that a nonempty set is countable exactly when it is the image of $\mathbb N$.

**Theorem (cited)** (Zorn's lemma; any set theory text): if $P$ is a nonempty partially ordered set in which every chain has an upper bound, then $P$ has a maximal element.

**Theorem (cited)** (the well-ordering theorem; any set theory text): every set admits a well-order.

Both statements are equivalent to the axiom of choice. This volume assumes them and proves everything else it uses, apart from the short list of cited theorems at the end of the book.

<a id="toolkit-t1"></a>

**Toolkit problem T1 [A first use of Zorn's lemma] ★**

Let $V$ be a vector space over a field $k$, and let $P$ be the set of linearly independent subsets of $V$, partially ordered by inclusion.

- **(a)** Show that the union of a nonempty chain in $P$ is linearly independent, so it is an upper bound for the chain. The key step: a finite subset of the union lies in a single member of the chain. Where did you use that the family is a chain? Give two linearly independent subsets of $\mathbb R^2$ whose union is dependent.
- **(b)** Check the empty chain carefully: which element of $P$ is an upper bound for it? Show that if every chain in a partially ordered set has an upper bound, including the empty chain, then the set is automatically nonempty.
- **(c)** Apply Zorn's lemma to obtain a maximal independent set $B$, and show that $B$ spans $V$: if $v\notin\operatorname{span}B$, then $B\cup\{v\}$ is independent. *(Choice: Zorn.)*
- **(d)** Adapt the argument to show that every independent set extends to a basis, and that every spanning set contains a basis. For the second, order the independent subsets of the spanning set.

<a id="toolkit-t2"></a>

**Toolkit problem T2 [Countable unions and where choice enters] ★**

- **(a)** Show that $(m,n)\mapsto2^{m-1}(2n-1)$ is a bijection $\mathbb N\times\mathbb N\to\mathbb N$. Deduce that a finite product of countable sets is countable.
- **(b)** Show that a nonempty set $A$ is countable exactly when there is a surjection $\mathbb N\to A$. For "surjection gives injection", send each $a\in A$ to its least preimage; check that no choice is made.
- **(c)** Let $A_1,A_2,\dots$ be countable sets, and suppose that for each $n$ with $A_n\ne\varnothing$ we are *given* a surjection $s_n:\mathbb N\to A_n$. Build a surjection from a subset of $\mathbb N\times\mathbb N$ onto $\bigcup_nA_n$, and conclude that $\bigcup_nA_n$ is countable.
- **(d)** Identify the choice. Part (b) shows that for each $n$ *some* surjection $s_n$ exists, but (c) needs the whole sequence $(s_n)$ at once. Explain why selecting it is an application of countable choice. Explain also why no choice is needed when the sets come with enumerations, as for $A_n=\{m/n:m\in\mathbb Z\}$, and deduce without choice that $\mathbb Q$ is countable. *(Choice: countable.)*

<a id="toolkit-t3"></a>

**Toolkit problem T3 [The first uncountable ordinal] ★★**

- **(a)** In a well-ordered set, show that every element $x$ that is not greatest has an **immediate successor** $x+1$, the least element of $\{y:y>x\}$. Show that there is no infinite strictly decreasing sequence $x_1>x_2>\cdots$.
- **(b)** Well-order an uncountable set, such as $\mathbb R$, to obtain an uncountable well-ordered set $W$. *(Choice: well-ordering.)* Construct an uncountable well-ordered set $\Omega$ in which every proper initial segment $\{x\in\Omega:x<w\}$ is countable. If $W$ does not already have this property, let $w_0$ be the least element of $W$ whose initial segment is uncountable, and take $\Omega=\{x\in W:x<w_0\}$. Check both required properties.
- **(c)** Show that $\Omega$ has no greatest element. Show that every countable subset $C\subseteq\Omega$ has a strict upper bound and a supremum in $\Omega$. For the upper bound, show that $\bigcup_{c\in C}\{x:x\le c\}$ is a countable union of countable sets ([T2](#toolkit-t2)), so it is not all of $\Omega$. For the supremum, take the least upper bound, which exists because the set of upper bounds is nonempty. What are the strict upper bound and the supremum of $C=\varnothing$? *(Choice: countable, through T2.)*
- **(d)** Write $[0,\omega_1)$ for $\Omega$ and $0$ for its least element, and let $[0,\omega_1]=[0,\omega_1)\cup\{\omega_1\}$, where $\omega_1$ is a new greatest element. Show that $[0,\omega_1]$ is well-ordered, that the successor of an element of $[0,\omega_1)$ lies in $[0,\omega_1)$, and that $\omega_1$ is not the supremum of any countable subset of $[0,\omega_1)$.

**Checkpoint.** Problem [1.5](#problem-1-5) gives $[0,\omega_1)$ and $[0,\omega_1]$ their order topologies. Note that $[0,\omega_1)$ is "long" in a precise sense: no countable subset reaches its end. This is the feature that sequences cannot see (Problems [4.6](#problem-4-6) and [7.8](#problem-7-8)).

<a id="chapter-1"></a>

# Chapter 1. Topologies and continuous maps

## Core proof path

- **[1.1](#problem-1-1)**: Generate topologies from bases and subbases, and compare two topologies through their bases. Every later topology (metric, order, product, initial, quotient) is built or compared this way.
- **[1.2](#problem-1-2)**: Describe the closure through neighborhoods. The net and filter descriptions of closure in Chapters 4 and 6 ([4.2](#problem-4-2), [6.4](#problem-6-4)) start from [1.2](#problem-1-2)(a).
- **[1.3](#problem-1-3)**: Prove the equivalent forms of continuity and the pasting lemma. Testing continuity on a subbasis is the key step in the universal property of initial topologies ([2.1](#problem-2-1)); the pasting lemma is used for paths ([3.2](#problem-3-2)) and gluing ([2.5](#problem-2-5)).
- **[1.5](#problem-1-5)**: Build order topologies, used for $\mathbb R$ and for the long line $[0,\omega_1]$ of Part II.
- **[1.6](#problem-1-6)**: Separate points: T1 and Hausdorff spaces, unique limits, and the closed diagonal.
- **Two proofs:** none in this chapter. The neighborhood descriptions of closure and continuity in [1.2](#problem-1-2) and [1.3](#problem-1-3) are what Chapters 4–6 translate into nets and filters.

**Definitions.** A **topology** on a set $X$ is a family $\tau$ of subsets of $X$, the **open sets**, that contains $\varnothing$ and $X$ and is closed under arbitrary unions and finite intersections. A set is **closed** if its complement is open. If $\tau\subseteq\tau'$, then $\tau$ is **coarser** than $\tau'$ and $\tau'$ is **finer** than $\tau$. The **discrete** topology (all subsets) is the finest topology on $X$, and the **indiscrete** topology $\{\varnothing,X\}$ is the coarsest. On an infinite set, the **cofinite** topology consists of $\varnothing$ and the sets with finite complement. A **basis** for $\tau$ is a family $\mathcal B\subseteq\tau$ such that every open set is a union of members of $\mathcal B$; a **subbasis** is a family $\mathcal S\subseteq\tau$ whose finite intersections form a basis (Problem [1.1](#problem-1-1)(b)). A **neighborhood** of $x$ is any set containing an open set containing $x$. A family $\mathcal V$ of neighborhoods of $x$ is a **neighborhood base at $x$** if every neighborhood of $x$ contains a member of $\mathcal V$. For $A\subseteq X$, the **closure** $\overline A$ is the intersection of all closed sets containing $A$; the **interior** $\operatorname{int}A$ is the union of all open sets contained in $A$; the **boundary** is $\partial A=\overline A\setminus\operatorname{int}A$; and $A$ is **dense** if $\overline A=X$. The **subspace topology** on $A\subseteq X$ is $\{U\cap A:U\text{ open in }X\}$; subsets of a space carry it unless we say otherwise (Problem [2.1](#problem-2-1)(d) identifies it as an initial topology). A point $x$ is **isolated** if $\{x\}$ is open. A map $f:X\to Y$ is **continuous** if $f^{-1}(V)$ is open for every open $V\subseteq Y$, and **continuous at $x$** if $f^{-1}(W)$ is a neighborhood of $x$ for every neighborhood $W$ of $f(x)$. A **homeomorphism** is a continuous bijection whose inverse is continuous; we write $X\cong Y$. A sequence $(x_n)$ **converges** to $x$, written $x_n\to x$, if for every neighborhood $V$ of $x$ there is an $N$ with $x_n\in V$ for all $n\ge N$. A space is **T1** if every singleton is closed, and **Hausdorff** if distinct points have disjoint open neighborhoods. In a metric space $(X,d)$, the **open ball** is $B(x,r)=\{y:d(x,y)<r\}$ and the **closed ball** is $\overline B(x,r)=\{y:d(x,y)\le r\}$, which in general is not the closure of $B(x,r)$ (Problem [1.4](#problem-1-4)). The **metric topology** consists of the sets $U$ such that each $x\in U$ has some $B(x,r)\subseteq U$, and a space is **metrizable** if its topology is the metric topology of some metric. A **normed space** is a real vector space with a norm $\|\cdot\|$, viewed as a metric space with $d(x,y)=\|x-y\|$; $\mathbb R^n$ carries the Euclidean norm unless we say otherwise. The *Sorgenfrey line* $\mathbb R_\ell$ is defined in [1.1](#problem-1-1)(c), and the *order topology* in [1.5](#problem-1-5).

**Worked example: one set, three closures.** Let $A=(0,1]\cup\{2\}\subseteq\mathbb R$. In the usual topology, $\overline A=[0,1]\cup\{2\}$, $\operatorname{int}A=(0,1)$ and $\partial A=\{0,1,2\}$: every interval around $0$ meets $A$, while the interval $(1.5,2.5)$ around $2$ is not contained in $A$. In the cofinite topology on $\mathbb R$, the closed sets are $\mathbb R$ and the finite sets. Since $A$ is infinite, $\overline A=\mathbb R$; since $\mathbb R\setminus A$ is infinite, no nonempty open set lies in $A$, so $\operatorname{int}A=\varnothing$ and $\partial A=\mathbb R$. In the discrete topology, $\overline A=\operatorname{int}A=A$ and $\partial A=\varnothing$. The set is the same each time; what changes is which neighborhoods are available to test it.

<a id="problem-1-1"></a>

**Problem 1.1 [Core: bases and subbases] ★**

- **(a)** *(The basis criterion.)* Let $\mathcal B$ be a family of subsets of a set $X$. Show that the unions of subfamilies of $\mathcal B$ form a topology exactly when $\mathcal B$ covers $X$ and, whenever $x\in B_1\cap B_2$ with $B_1,B_2\in\mathcal B$, some $B_3\in\mathcal B$ satisfies $x\in B_3\subseteq B_1\cap B_2$. Then show that a family $\mathcal B$ of open sets of a space is a basis for its topology exactly when, for every open $U$ and every $x\in U$, some $B\in\mathcal B$ satisfies $x\in B\subseteq U$.
- **(b)** *(Subbases.)* Let $\mathcal S$ be any family of subsets of $X$. Show that the finite intersections of members of $\mathcal S$ form a basis, where the empty intersection is read as $X$. Show that the topology this basis generates is the coarsest topology containing $\mathcal S$, that is, the intersection of all topologies containing $\mathcal S$. What goes wrong without the convention on the empty intersection when $\mathcal S$ does not cover $X$, for example when $\mathcal S=\varnothing$?
- **(c)** *(Comparing topologies.)* Let $\mathcal B$ and $\mathcal B'$ be bases for topologies $\tau$ and $\tau'$ on $X$. Show that $\tau\subseteq\tau'$ exactly when for every $B\in\mathcal B$ and $x\in B$ there is a $B'\in\mathcal B'$ with $x\in B'\subseteq B$. Test the criterion twice. First, the open discs and the open squares in $\mathbb R^2$ generate the same topology. Second, the half-open intervals $[a,b)$ form a basis for a topology on $\mathbb R$; the resulting space is the **Sorgenfrey line** $\mathbb R_\ell$. Show that this topology is strictly finer than the usual one.
- **(d)** *(Metric topologies.)* In a metric space, show that the open balls form a basis for the metric topology. The key step is the triangle inequality: a point of $B(x,r)\cap B(y,s)$ is the center of a ball inside both. Deduce that open balls are open. For $A\subseteq X$, show that the sets $B(a,r)\cap A$ with $a\in A$, which are the balls of the restricted metric, form a basis for the subspace topology on $A$: metric subspaces and topological subspaces agree.

<a id="problem-1-2"></a>

**Problem 1.2 [Core: closure, interior, boundary] ★**

- **(a)** Show that $x\in\overline A$ exactly when every neighborhood of $x$ meets $A$, and that it suffices to test the members of one neighborhood base at $x$, for example the basic open sets containing $x$. Deduce that $\overline A$ is the smallest closed set containing $A$, and that $A$ is closed exactly when $A=\overline A$.
- **(b)** Show that $\operatorname{int}A$ is the largest open subset of $A$, that $\operatorname{int}A=X\setminus\overline{X\setminus A}$, and that $\partial A=\overline A\cap\overline{X\setminus A}$. Deduce that $\partial A$ is closed. Compute the closure, interior and boundary of $\mathbb Q$ in $\mathbb R$.
- **(c)** Show that $\overline{A\cup B}=\overline A\cup\overline B$. Show that $\overline{A\cap B}\subseteq\overline A\cap\overline B$, with strict inclusion for $A=\mathbb Q$ and $B=\mathbb R\setminus\mathbb Q$. Show that the closure of an infinite union can be strictly larger than the union of the closures, using $A_n=\{1/n\}$ in $\mathbb R$.
- **(d)** Show that $A$ is dense exactly when it meets every nonempty open set. If $D$ is dense and $U$ is open, show that $U\subseteq\overline{U\cap D}$. Show that $\mathbb Q$ is dense in $\mathbb R$ and in $\mathbb R_\ell$, and that every infinite subset of an infinite set with the cofinite topology is dense.

<a id="problem-1-3"></a>

**Problem 1.3 [Core: continuity in five forms] ★**

- **(a)** For a map $f:X\to Y$, show that the following are equivalent: (i) $f$ is continuous; (ii) preimages of closed sets are closed; (iii) $f^{-1}(S)$ is open for every $S$ in some fixed subbasis of $Y$; (iv) $f(\overline A)\subseteq\overline{f(A)}$ for every $A\subseteq X$; (v) $f$ is continuous at every point. For (iii) $\Rightarrow$ (i), use that preimages commute with unions and intersections; for (iv) $\Rightarrow$ (ii), apply (iv) to $A=f^{-1}(C)$. For metric spaces, show that (v) is the $\varepsilon$–$\delta$ definition. Show also that composites of continuous maps are continuous and that the restriction $f|_A$ of a continuous map to a subspace is continuous.
- **(b)** Let $S^1\subseteq\mathbb R^2$ be the unit circle and $e(t)=(\cos2\pi t,\sin2\pi t)$. Show that $e:[0,1)\to S^1$ is a continuous bijection but not a homeomorphism: find an open subset of $[0,1)$ whose image is not open in $S^1$. (Problem [3.8](#problem-3-8)(a) shows that the defect disappears when $[0,1)$ is replaced by $[0,1]$ with its endpoints identified.)
- **(c)** *(The pasting lemma.)* Let $X=A\cup B$ with $A$ and $B$ both closed, or both open. If $g:X\to Y$ is a map whose restrictions $g|_A$ and $g|_B$ are continuous, show that $g$ is continuous: write $g^{-1}(C)$ for closed $C$ as $(g|_A)^{-1}(C)\cup(g|_B)^{-1}(C)$. Show that the hypothesis cannot be dropped, using $X=[0,2]$, $A=[0,1)$, $B=[1,2]$ and $g$ the indicator function of $B$. Problem [2.3](#problem-2-3)(a) explains this as a statement about final topologies.

<a id="problem-1-4"></a>

**Problem 1.4 [Transfer: closed balls and closures of open balls] ★★**

Throughout, $(X,d)$ is a metric space and $r>0$.

- **(a)** Show that the closed ball $\overline B(x,r)$ is a closed set, and deduce that $\overline{B(x,r)}\subseteq\overline B(x,r)$.
- **(b)** In a normed space, show that equality holds. If $\|y-x\|=r$, the points $x+t(y-x)$ with $0\le t<1$ lie in $B(x,r)$ and converge to $y$ as $t\to1$. Which property of a norm did this use that a general metric lacks?
- **(c)** Show that the inclusion is strict in two cases, and compute both sets in each: the discrete metric ($d(x,y)=1$ for $x\ne y$) on a set with at least two points, with $r=1$; and the subspace $X=\{0\}\cup[1,2]$ of $\mathbb R$, with $x=0$ and $r=1$.
- **(d)** Call two metrics on $X$ **equivalent** if they induce the same topology. Using [1.1](#problem-1-1)(c), show that $d$ and $d'$ are equivalent exactly when every $d$-ball about a point $x$ contains a $d'$-ball about $x$, and conversely. Show that $\min(d,1)$ is equivalent to $d$, and that on $\mathbb R$ the metric $|\arctan x-\arctan y|$ is equivalent to $|x-y|$. Then show that an equivalent metric can change boundedness, completeness and the closed balls themselves: for $\min(d,1)$ the closed ball $\overline B(x,1)$ is all of $X$, and $\mathbb R$ is not complete for the arctangent metric. Conclude that $\overline B(x,r)$ is a metric notion, not a topological one.

<a id="problem-1-5"></a>

**Problem 1.5 [Core: order topologies] ★**

Let $(L,\le)$ be a totally ordered set. Write $(a,b)=\{x:a<x<b\}$, $(\leftarrow,b)=\{x:x<b\}$ and $(a,\to)=\{x:x>a\}$, and use $[a,b)$, $(a,c]$ and so on in the usual way. The **order topology** on $L$ is the topology with subbasis the **open rays** $(\leftarrow,b)$ and $(a,\to)$, for $a,b\in L$.

- **(a)** Show that $L$, the open rays and the open intervals $(a,b)$ form a basis for the order topology ([1.1](#problem-1-1)(b)). Show that the order topology is Hausdorff: for $x<y$, separate them by rays, distinguishing whether or not some $z$ satisfies $x<z<y$. If $L$ has a least element $0$, then $(\leftarrow,b)=[0,b)$, so the basis consists of $L$ and the sets $[0,b)$, $(a,b)$ and $(a,\to)$.
- **(b)** Now let $L$ be well-ordered, with least element $0$. Using successors ([T3](#toolkit-t3)(a)), and treating a greatest element separately, show that $\{0\}$ and every $(a,c]$ with $a<c$ are open. Show that for $c>0$ the sets $(a,c]$ with $a<c$ form a neighborhood base at $c$.
- **(c)** Show that the order topology on $\mathbb R$ is its metric topology.
- **(d)** Let $m\in L$ and let $M=\{x\in L:x<m\}$ be an initial segment. Show that the subspace topology on $M$ equals the order topology of $M$ with its own order. Apply this to $[0,\omega_1)\subseteq[0,\omega_1]$ ([T3](#toolkit-t3)(d)). Show that the two topologies differ on the subset $[0,1)\cup\{2\}$ of $\mathbb R$.

<a id="problem-1-6"></a>

**Problem 1.6 [Core: T1 and Hausdorff] ★**

- **(a)** Show that Hausdorff spaces are T1 and that metric spaces are Hausdorff. Show that a sequence in a Hausdorff space has at most one limit. In the indiscrete topology on a set with at least two points, find all limits of a constant sequence.
- **(b)** Show that $X$ is T1 exactly when for any two distinct points $x,y$ some open set contains $x$ but not $y$. Show that a finite T1 space is discrete.
- **(c)** Show that the cofinite topology on an infinite set is T1 but not Hausdorff: any two nonempty open sets meet. (Problem [6.5](#problem-6-5)(c) shows that in this space a sequence of distinct points converges to every point.)
- **(d)** Give $X\times X$ the product topology, whose basis is the sets $U\times V$ with $U,V$ open in $X$ (a basis by [1.1](#problem-1-1)(a); Problem [2.2](#problem-2-2) develops products in general). Show that $X$ is Hausdorff exactly when the diagonal $\Delta=\{(x,x):x\in X\}$ is closed in $X\times X$. The key step: $U\times V$ misses $\Delta$ exactly when $U\cap V=\varnothing$.

<a id="exit-1"></a>

**Exit 1 [What a continuous bijection preserves] ★★**

- **(a)** Let $f:X\to Y$ be a continuous bijection. Transport the topology of $Y$ to $X$ along $f$, and show that it is coarser than the topology of $X$; show that $f$ is a homeomorphism exactly when the two topologies coincide. So the question "what does a continuous bijection preserve?" becomes "which properties pass from a topology to a finer one, and which to a coarser one?"
- **(b)** For each of the following properties, decide whether it passes to finer topologies on the same set, to coarser ones, to both, or to neither, and give a counterexample for each failure: T1; Hausdorff; discrete; indiscrete; "the subset $A$ is dense"; "the sequence $(x_n)$ converges to $x$"; "the point $x$ is isolated". Which of them are preserved by homeomorphisms?
- **(c)** Some properties of a metric space are not preserved even by homeomorphisms. Show this for boundedness and completeness, using $(0,1)\cong\mathbb R$, and for the equality $\overline{B(x,r)}=\overline B(x,r)$, using [1.4](#problem-1-4)(b) and (d). Which notions of this chapter are **topological**, that is, defined from the open sets alone?

<a id="chapter-2"></a>

# Chapter 2. Making new spaces

## Core proof path

- **[2.1](#problem-2-1)**: Construct initial topologies and prove their universal property: a map *into* $X$ is continuous exactly when its composites are. This is export E12 (first half); Analysis Book III builds the weak and weak-* topologies on it, and [6.7](#problem-6-7) adds the net and filter half.
- **[2.2](#problem-2-2)**: Specialize to products: the finite-coordinate basis, open projections, maps into products, and the failure of the box topology. Chapters 4, 6 and 9 rest on this description.
- **[2.3](#problem-2-3)**: Construct final topologies and quotient maps: a map *out of* $Y$ is continuous exactly when its composites are. Recognize quotient maps by openness or closedness.
- **[2.5](#problem-2-5)**: Glue spaces along a closed subspace, as a pushout. Cell complexes ([3.9](#problem-3-9)) are built by repeated gluing.
- **Two proofs:** none in this chapter. The universal property [2.1](#problem-2-1)(b) is proved again with filters and with nets in [6.7](#problem-6-7), as a Three proofs problem; compare the traditional proof here.

**Definitions.** Let $X$ be a set. Given maps $f_i:X\to Y_i$ ($i\in I$) into spaces, the **initial topology** on $X$ is the coarsest topology making every $f_i$ continuous ([2.1](#problem-2-1)). Given maps $g_i:Y_i\to X$ from spaces, the **final topology** on $X$ is the finest topology making every $g_i$ continuous: $U\subseteq X$ is open exactly when every $g_i^{-1}(U)$ is open ([2.3](#problem-2-3)). The **product** $\prod_{i\in I}X_i$ of spaces is the set of families $x=(x_i)_{i\in I}$ with $x_i\in X_i$, with projections $\pi_i(x)=x_i$ and the **product topology**, the initial topology for the projections. Its subbasic open sets $\pi_i^{-1}(U)$ are called **cylinders**. The **box topology** on the same set has as basis all products $\prod_iU_i$ with every $U_i$ open. A surjection $q:X\to Y$ between spaces is a **quotient map** if $Y$ carries the final topology for $q$, that is, $V\subseteq Y$ is open exactly when $q^{-1}(V)$ is open. A subset $S\subseteq X$ is **saturated** for $q$ if $S=q^{-1}(q(S))$, that is, if $S$ is a union of fibers of $q$. For an equivalence relation $\sim$ on a space $X$, the **quotient space** $X/{\sim}$ is the set of classes with the final topology for the map $x\mapsto[x]$. For $A\subseteq X$, the space $X/A$ is the quotient by the relation whose classes are $A$ and the singletons outside $A$: it **collapses $A$ to a point**. The **disjoint union** $\bigsqcup_iY_i$ is the set $\bigcup_i\{i\}\times Y_i$ with the final topology for the inclusions $y\mapsto(i,y)$. A map is **open** (or **closed**) if it takes open (or closed) sets to open (or closed) sets. An **embedding** is an injective continuous map that is a homeomorphism onto its image with the subspace topology; it is a **closed** (or **open**) **embedding** if, in addition, its image is closed (or open).

**Worked example: the topology of one coordinate.** Give $\mathbb R^2$ the initial topology for the single map $\pi_1(x,y)=x$ into $\mathbb R$. Its open sets are the sets $U\times\mathbb R$ with $U$ open in $\mathbb R$. The points $(0,0)$ and $(0,1)$ have exactly the same neighborhoods, so the space is not T1. A sequence $(x_n,y_n)$ converges to $(a,b)$ exactly when $x_n\to a$, whatever the $y_n$ do: the sequence $(1/n,n)$ converges to every point of the $y$-axis. Adding $\pi_2$ to the family gives the product topology, which is the Euclidean topology on $\mathbb R^2$ ([2.2](#problem-2-2)(a) and [1.1](#problem-1-1)(c)). The initial topology contains exactly as many open sets as the maps demand, and no more.

<a id="problem-2-1"></a>

**Problem 2.1 [Core: initial topologies] ★★**

Let $X$ be a set and $f_i:X\to Y_i$ ($i\in I$) maps into spaces.

- **(a)** Show that there is a coarsest topology on $X$ making every $f_i$ continuous, the *initial topology*, and that the sets $f_i^{-1}(V)$, with $i\in I$ and $V$ open in $Y_i$, form a subbasis for it ([1.1](#problem-1-1)(b)). Show that it is enough to let $V$ range over a subbasis of each $Y_i$. Test case: describe the open sets of the initial topology on $\mathbb R$ for the single map $x\mapsto x^2$ into $\mathbb R$, and decide whether this topology is Hausdorff.
- **(b)** *(Universal property.)* **Give $X$ the initial topology. Prove that a map $g:Z\to X$ from any space $Z$ is continuous exactly when every composite $f_i\circ g$ is continuous.** For "if", check preimages of subbasic sets ([1.3](#problem-1-3)(a)(iii)). Then show that the property characterizes the initial topology: if a topology $\tau$ on $X$ has it for every $Z$, then $\tau$ is the initial topology. Apply the property to the identity maps between $(X,\tau)$ and $X$ with the initial topology, in both directions.
- **(c)** *(Transitivity.)* Suppose that each $Y_i$ itself carries the initial topology for maps $g_{ij}:Y_i\to Z_{ij}$ ($j\in J_i$). Show that the initial topology on $X$ for the $f_i$ equals the initial topology for all the composites $g_{ij}\circ f_i$. Give two proofs: one with subbases, and one using only the universal property (b).
- **(d)** *(Special cases.)* **Show that the subspace topology on $A\subseteq X$ is the initial topology for the inclusion $A\hookrightarrow X$, and that the product topology on $\prod_iX_i$ is the initial topology for the projections.** (For products this is the definition in the Chapter 2 Definitions. What there is to check is that for $X\times X$ it gives the topology used in [1.6](#problem-1-6)(d): show that the finite intersections of the cylinders $\pi_1^{-1}(U)$ and $\pi_2^{-1}(V)$ are exactly the sets $U\times V$, as [2.2](#problem-2-2)(a) shows for products in general.) Deduce: the restriction of a continuous map to a subspace is continuous; a map $g:Z\to A$ into a subspace is continuous exactly when its composite with the inclusion is; and a map into a product is continuous exactly when its coordinates are. Show that an injective map $f:X\to Y$ is an embedding exactly when $X$ carries the initial topology for $f$.
- **(e)** *(Convergence.)* Show that a sequence $(x_n)$ converges to $x$ in the initial topology exactly when $f_i(x_n)\to f_i(x)$ for every $i$. The key step: a sequence converges to $x$ once it is eventually in every subbasic open set containing $x$. Problem [6.7](#problem-6-7)(a) proves the same statement for nets and filters; that is the second half of export E12. Compare with the worked example above.

<a id="problem-2-2"></a>

**Problem 2.2 [Core: products] ★**

Let $X=\prod_{i\in I}X_i$ with projections $\pi_i$.

- **(a)** Show that the finite intersections of cylinders form a basis for the product topology, and that they are exactly the sets $\prod_iU_i$ with every $U_i$ open in $X_i$ and $U_i=X_i$ for all but finitely many $i$. For a finite product, show that the product topology equals the box topology, and that on $\mathbb R^n=\mathbb R\times\cdots\times\mathbb R$ it is the Euclidean topology ([1.1](#problem-1-1)(c)).
- **(b)** Show that each $\pi_i$ is continuous and open. For openness, take a point of a nonempty basic open set and change its $i$th coordinate; no choice is needed. Show that $\pi_1:\mathbb R^2\to\mathbb R$ is not closed, using the hyperbola $\{(x,y):xy=1\}$.
- **(c)** *(Maps into a product.)* Show directly from (a) that $g:Z\to X$ is continuous exactly when every $\pi_i\circ g$ is continuous, by computing the preimage of a basic open set. Compare this proof with [2.1](#problem-2-1)(b). As an application, if $f,g:Z\to Y$ are continuous and $Y$ is Hausdorff, show that $\{z:f(z)=g(z)\}$ is closed, using the map $z\mapsto(f(z),g(z))$ and [1.6](#problem-1-6)(d).
- **(d)** *(The box topology.)* On $\mathbb R^{\mathbb N}$, show that the diagonal map $t\mapsto(t,t,t,\dots)$ from $\mathbb R$ is continuous into the product topology but not into the box topology: compute the preimage of $\prod_n(-1/n,1/n)$. Which half of (c) fails for the box topology?
- **(e)** Show that a product of Hausdorff spaces is Hausdorff. For subsets $A_i\subseteq X_i$, show that $\overline{\prod_iA_i}=\prod_i\overline{A_i}$. Where does the inclusion $\supseteq$ need a point of $\prod_iA_i$, and why does that use the axiom of choice when $I$ is infinite? *(Choice: a product of nonempty sets is nonempty.)*

<a id="problem-2-3"></a>

**Problem 2.3 [Core: final topologies and quotients] ★★**

- **(a)** Let $X$ be a set and $g_i:Y_i\to X$ maps from spaces. Show that the sets $U$ with every $g_i^{-1}(U)$ open form a topology, the finest one making every $g_i$ continuous. **Universal property:** prove that a map $h:X\to Z$ is continuous exactly when every $h\circ g_i$ is continuous. Recover the pasting lemma ([1.3](#problem-1-3)(c)): when $X=A\cup B$ with $A,B$ both closed or both open, the topology of $X$ is the final topology for the two inclusions.
- **(b)** *(Quotient maps.)* For a quotient map $q:X\to Y$, show that $V\mapsto q^{-1}(V)$ is a bijection from the open sets of $Y$ to the saturated open sets of $X$. Show that a continuous map $h:X\to Z$ that is constant on each fiber of $q$ factors uniquely as $h=\bar h\circ q$ with $\bar h:Y\to Z$ continuous. Show that a bijective quotient map is a homeomorphism.
- **(c)** Show that a continuous surjection that is open, or closed, is a quotient map. Deduce that $\pi_1:\mathbb R^2\to\mathbb R$ is a quotient map, although it is not closed ([2.2](#problem-2-2)(b)).
- **(d)** Show that a composite of quotient maps is a quotient map. Show that if $A\subseteq X$ is saturated and open (or saturated and closed), then the restriction $q|_A:A\to q(A)$ is a quotient map. Show that this fails without saturation: let $X=[0,1]\cup[2,3]$, let $q:X\to[0,2]$ be $x\mapsto x$ on $[0,1]$ and $x\mapsto x-1$ on $[2,3]$, show that $q$ is a closed continuous surjection, and show that the restriction of $q$ to $A=[0,1)\cup[2,3]$ is a continuous bijection onto $[0,2]$ that is not a homeomorphism, hence not a quotient map.
- **(e)** *(Disjoint unions.)* Show that $U\subseteq\bigsqcup_iY_i$ is open exactly when each $U\cap(\{i\}\times Y_i)$ corresponds to an open subset of $Y_i$. Show that each inclusion $Y_i\to\bigsqcup_iY_i$ is an embedding with open and closed image, and that maps out of a disjoint union are continuous exactly when their restrictions to the summands are.

<a id="problem-2-4"></a>

**Problem 2.4 [Transfer: quotients that misbehave] ★★**

- **(a)** Let $\mathbb R/\mathbb Q$ be the coset space of the additive group, that is, the quotient of $\mathbb R$ by $x\sim y$ when $x-y\in\mathbb Q$. Show that every nonempty saturated open subset of $\mathbb R$ is all of $\mathbb R$, so $\mathbb R/\mathbb Q$ is indiscrete. Deduce that a continuous map $\mathbb R\to\mathbb R$ that is constant on the cosets of $\mathbb Q$ is constant.
- **(b)** *(The line with two origins.)* Let $X$ be the quotient of $\mathbb R\times\{0,1\}$ (two disjoint copies of $\mathbb R$) by $(x,0)\sim(x,1)$ for $x\ne0$, with quotient map $q$. Show that $q$ is open. Show that each $q(\mathbb R\times\{i\})$ is open and homeomorphic to $\mathbb R$ by $q$, so every point of $X$ has an open neighborhood homeomorphic to $\mathbb R$. Show that $X$ is not Hausdorff: the two origins $q(0,0)$ and $q(0,1)$ cannot be separated. (This is why manifolds are required to be Hausdorff.)
- **(c)** *(Products of quotient maps.)* If $q:X\to Y$ is an open quotient map, show that $q\times1_Z:X\times Z\to Y\times Z$ is open, hence a quotient map, for every space $Z$. Problem 14.3(c) shows that $q\times1_Z$ is a quotient map for every quotient map $q$ when $Z$ is locally compact Hausdorff. Neither hypothesis can be dropped: *(Challenge ★★★.)* Let $q:\mathbb R\to\mathbb R/\mathbb Z$ collapse the subset $\mathbb Z$ to one point (this is not the circle group). Prove that $q\times1_{\mathbb Q}:\mathbb R\times\mathbb Q\to(\mathbb R/\mathbb Z)\times\mathbb Q$ is not a quotient map. Choose irrationals $c_n$ ($n\in\mathbb Z$) with $c_n\to0$ as $|n|\to\infty$, for example $c_0=\sqrt2$ and $c_n=\sqrt2/|n|$, and let
  $$W=\{(y,x)\in\mathbb R\times\mathbb Q:\ |y-n|<\min(\tfrac12,|x-c_n|)\text{ for some }n\in\mathbb Z\}.$$
  Show that $W$ is open and saturated and contains $\mathbb Z\times\mathbb Q$. Show that the image of $W$ contains no basic neighborhood $V\times\bigl((-\delta,\delta)\cap\mathbb Q\bigr)$ of the point $([\mathbb Z],0)$: for a rational $x$ very close to some $c_n$ with $|c_n|<\delta$, the set $W$ allows only a very thin interval around the integer $n$. (Compare *Category Theory Through Problems* 8.8(c), which uses the same construction.)

<a id="problem-2-5"></a>

**Problem 2.5 [Core: gluing as a pushout] ★★**

Let $X$ and $Y$ be spaces, $A\subseteq Y$ a closed subspace, and $f:A\to X$ a continuous map. The **adjunction space** $X\cup_fY$ is the quotient of $X\sqcup Y$ by the equivalence relation generated by $a\sim f(a)$ for $a\in A$.

- **(a)** Show that the equivalence classes are the sets $\{x\}\cup f^{-1}(x)$ for $x\in X$ and the singletons $\{y\}$ for $y\in Y\setminus A$. Show that the composite $X\to X\sqcup Y\to X\cup_fY$ is a closed embedding: the saturation of a closed $C\subseteq X$ is $C\sqcup f^{-1}(C)$, which is closed because $A$ is closed in $Y$. Show that $Y\setminus A\to X\cup_fY$ is an embedding onto an open subset.
- **(b)** *(Universal property.)* Show that $X\cup_fY$, with the maps $X\to X\cup_fY$ and $Y\to X\cup_fY$, is a pushout of $X\xleftarrow{f}A\hookrightarrow Y$: for continuous $g:X\to Z$ and $h:Y\to Z$ with $g\circ f=h|_A$, there is exactly one continuous $k:X\cup_fY\to Z$ restricting to $g$ and $h$. Use [2.3](#problem-2-3)(b) and (e), and prove both existence and uniqueness.
- **(c)** Let $X=Y=[0,1]$, $A=\{0\}$ and $f(0)=1$, so the endpoint $1$ of the first copy is glued to the endpoint $0$ of the second. Use (b) with $g(x)=x$ and $h(y)=1+y$ to obtain a continuous bijection $X\cup_fY\to[0,2]$, and show that its inverse is continuous by the pasting lemma ([1.3](#problem-1-3)(c)) on the closed sets $[0,1]$ and $[1,2]$. Compare *Category Theory Through Problems* 4.2(d).

<a id="exit-2"></a>

**Exit 2 [Initial for maps in, final for maps out] ★★**

- **(a)** Explain why the universal property of an initial topology ([2.1](#problem-2-1)(b)) tests maps *into* $X$, and that of a final topology ([2.3](#problem-2-3)(a)) tests maps *out of* $X$. Which way would fail, and why? Consider the identity map of $X$ in each case.
- **(b)** For continuous $f,g:X\to Y$, show that the subspace $\{x:f(x)=g(x)\}$ with its inclusion is an equalizer in the category of spaces, and that $Y/{\approx}$, where $\approx$ is the equivalence relation generated by $f(x)\approx g(x)$, is a coequalizer. Identify the product ([2.2](#problem-2-2)), the disjoint union ([2.3](#problem-2-3)(e)) and the adjunction space ([2.5](#problem-2-5)) as limits or colimits.
- **(c)** In the language of *Category Theory Through Problems* (Chapter 4 and Problem 4.2), formulate the pattern: a limit of spaces is the limit of the underlying sets with the initial topology for the limit projections, and a colimit is the colimit of the underlying sets with the final topology for the colimit inclusions. Why is the coarsest topology the right choice for limits and the finest the right choice for colimits?

<a id="chapter-3"></a>

# Chapter 3. Connectedness, compactness, countability

## Core proof path

- **[3.1](#problem-3-1), [3.2](#problem-3-2)**: Connectedness, components and path components; in a locally path-connected space the two kinds of component agree (export E13, second half). Volume II's $\pi_0$ starts here.
- **[3.4](#problem-3-4)**: The basic facts on compactness, ending with: a continuous bijection from a compact space onto a Hausdorff space is a homeomorphism. Every identification of a quotient in [3.8](#problem-3-8) and [3.9](#problem-3-9) uses it.
- **[3.5](#problem-3-5)**: The tube lemma, compactness of finite products and of $[0,1]$, and Heine–Borel. These are the traditional proofs that Part II revisits ([7.5](#problem-7-5), [7.10](#problem-7-10), [9.1](#problem-9-1)).
- **[3.6](#problem-3-6)**: Compactness in metric spaces: Lebesgue numbers, uniform continuity, and the equivalence of compactness, sequential compactness, and completeness with total boundedness.
- **[3.7](#problem-3-7)**: The countability axioms, with the Sorgenfrey line as a running counterexample (11.2, 11.3, 12.2).
- **[3.9](#problem-3-9)**: Finite cell complexes as iterated adjunction spaces, which are compact and Hausdorff; Volume II's running examples.
- **Two proofs:** none in this chapter. The proofs in [3.4](#problem-3-4) and [3.5](#problem-3-5) are the *traditional* column of Part II's Three proofs problems ([7.5](#problem-7-5), [7.7](#problem-7-7), [7.9](#problem-7-9), [7.10](#problem-7-10), [9.1](#problem-9-1)); come back and compare them there.

**Definitions.** A space is **connected** if it is not the union of two disjoint nonempty open sets; such a pair is a **separation**. A subset is connected if it is connected in the subspace topology. The singletons are connected, and so is the empty space $\varnothing$, since it is not the union of two disjoint *nonempty* open sets. We follow Munkres in this convention; some authors require a connected space to be nonempty. An **interval** is a subset $J\subseteq\mathbb R$ such that $x<z<y$ with $x,y\in J$ implies $z\in J$. A **path** from $x$ to $y$ is a continuous map $\gamma:[0,1]\to X$ with $\gamma(0)=x$ and $\gamma(1)=y$, and $X$ is **path-connected** if any two points are joined by a path. The **components** of $X$ are the classes of the relation "$x$ and $y$ lie in a common connected subset", and the **path components** are the classes of "$x$ and $y$ are joined by a path" ([3.2](#problem-3-2)(a) shows these are equivalence relations). The empty space is path-connected as well, vacuously. Here is where the convention on $\varnothing$ matters, and why it is harmless. Components and path components are equivalence classes of points, so each of them is nonempty; the empty space is connected but has no components at all, and $\pi_0(\varnothing)=\varnothing$ ([3.2](#problem-3-2)(d)). The convention makes [3.1](#problem-3-1)(c) exact, because $\varnothing$ is an interval, and it lets [3.1](#problem-3-1)(b) include products with an empty factor. A space is **locally path-connected** if every neighborhood of each point $x$ contains a path-connected open neighborhood of $x$. An **open cover** of $X$ is a family of open sets with union $X$, and a **subcover** is a subfamily that still covers. A space is **compact** if every open cover has a finite subcover; we do not require compact spaces to be Hausdorff. A subset is compact if it is compact in the subspace topology. A space is **sequentially compact** if every sequence has a convergent subsequence. In a metric space, the **diameter** of a nonempty set $S$ is $\operatorname{diam}S=\sup\{d(x,y):x,y\in S\}$; $S$ is **bounded** if its diameter is finite; $X$ is **totally bounded** if for every $\varepsilon>0$ finitely many balls of radius $\varepsilon$ cover $X$; and $d(x,A)=\inf_{a\in A}d(x,a)$ for nonempty $A$. A **Lebesgue number** for an open cover of a metric space is a $\delta>0$ such that every subset of diameter less than $\delta$ lies in some member of the cover. A space is **first countable** if every point has a countable neighborhood base, **second countable** if its topology has a countable basis, **separable** if it has a countable dense subset, and **Lindelöf** if every open cover has a countable subcover. Finally, $S^n=\{x\in\mathbb R^{n+1}:|x|=1\}$ and $D^n=\{x\in\mathbb R^n:|x|\le1\}$, so that $S^{n-1}\subseteq D^n$ is the boundary sphere.

**Worked example: three faces of non-compactness.** The interval $(0,1]$ fails compactness in three ways at once. The open cover $\{(1/n,1]:n\in\mathbb N\}$ has no finite subcover, since a finite subfamily has union $(1/N,1]$. The continuous function $1/x$ is unbounded, so the extreme value theorem ([3.4](#problem-3-4)(d)) fails. The sequence $1/n$ has no subsequence converging in $(0,1]$. In $[0,1]$ all three failures disappear, and the point $0$ is responsible for each repair. Problem [3.6](#problem-3-6) shows that for metric spaces these three faces of compactness are one property, and Part II shows that in general spaces they come apart.

<a id="problem-3-1"></a>

**Problem 3.1 [Core: connectedness] ★**

- **(a)** Show that $X$ is connected exactly when every continuous map $X\to\{0,1\}$, with the discrete topology on $\{0,1\}$, is constant; use this form in the rest of the problem. Show that continuous images of connected sets are connected. Show that if $A$ is connected and $A\subseteq B\subseteq\overline A$, then $B$ is connected; in particular $\overline A$ is connected. Show that a union of connected sets that all contain one point $p$ is connected.
- **(b)** *(Products.)* Show that $X\times Y$ is connected when $X$ and $Y$ are: fix $(a,b)$ and write $X\times Y$ as the union over $x\in X$ of the connected sets $(\{x\}\times Y)\cup(X\times\{b\})$, which all contain $(a,b)$. Deduce the result for finite products. For an arbitrary product of nonempty connected spaces $X_i$, fix a point $a\in\prod_iX_i$ *(Choice: a product of nonempty sets is nonempty)*, and let $D$ be the set of points that differ from $a$ in only finitely many coordinates. Show that $D$ is a union of connected sets containing $a$, each homeomorphic to a finite product, and that $D$ meets every nonempty basic open set ([2.2](#problem-2-2)(a)). Conclude that $\prod_iX_i$ is connected. If some $X_i$ is empty, the product is empty, and so connected by the convention in the Definitions.
- **(c)** Show that every interval in $\mathbb R$ is connected by a supremum argument. Suppose $J=U\cup V$ is a separation with $a\in U$, $b\in V$ and $a<b$, put $s=\sup\{t\in[a,b]:[a,t]\subseteq U\}$, and show that $s$ can lie in neither $U$ nor $V$. Conversely, show that every connected subset of $\mathbb R$ is an interval.
- **(d)** *(Intermediate value theorem.)* Show that if $X$ is connected and $f:X\to\mathbb R$ is continuous, then $f(X)$ is an interval. Deduce that every continuous map $[0,1]\to[0,1]$ has a fixed point.

<a id="problem-3-2"></a>

**Problem 3.2 [Core: components and path components] ★★**

- **(a)** Show that the components of $X$ form a partition of $X$ into connected closed sets, and that every connected subset lies in a single component ([3.1](#problem-3-1)(a)). Show that path-connected spaces are connected. Show that "joined by a path" is an equivalence relation: reverse a path by $t\mapsto\gamma(1-t)$, and concatenate two paths using the pasting lemma ([1.3](#problem-1-3)(c)). Show that each path component lies in a component. Part (b) shows that path components need not be closed.
- **(b)** *(The topologist's sine curve.)* Let $S=\{(x,\sin(1/x)):0<x\le1\}\subseteq\mathbb R^2$. Show that $\overline S=S\cup(\{0\}\times[-1,1])$ and that $\overline S$ is connected. Show that $\overline S$ is not path-connected. Suppose $\gamma=(\gamma_1,\gamma_2)$ is a path in $\overline S$ from $(0,0)$ to $(1,\sin1)$. Let $t_0$ be the largest time with $\gamma_1(t_0)=0$, and use the intermediate value theorem to find times $t_k\downarrow t_0$ with $\gamma_2(t_k)=(-1)^k$, which contradicts continuity of $\gamma_2$ at $t_0$. Deduce that $\overline S$ has one component but two path components, and that the path component $S$ is not closed.
- **(c)** *(Export E13, second half.)* Show that open subsets of a normed space are locally path-connected, because balls are convex. Show that open subsets of locally path-connected spaces are locally path-connected. Then prove: **in a locally path-connected space, the path components are open, and they are exactly the components.** The key steps: a path component is open; its complement is a union of other path components, so it is also closed; and a nonempty open and closed subset of a connected set is the whole set. Deduce that the components of an open subset of $\mathbb R^n$ are open, and that there are at most countably many of them.
- **(d)** *($\pi_0$ as a functor.)* Write $\pi_0(X)$ for the set of path components of $X$. Show that a continuous map $f:X\to Y$ sends each path component into a path component, and so induces a map $\pi_0(f):\pi_0(X)\to\pi_0(Y)$. Check that $\pi_0(1_X)=1_{\pi_0(X)}$ and $\pi_0(g\circ f)=\pi_0(g)\circ\pi_0(f)$, so that $\pi_0$ is a functor from spaces to sets (compare *Category Theory Through Problems* 2.9). Deduce that homeomorphic spaces have path components in bijection. What are $\pi_0(\varnothing)$ and $\pi_0(\{p\})$? Why is a nonempty space path-connected exactly when $\pi_0(X)$ has one element? Prove that $\mathbb R\not\cong\mathbb R^2$ and $[0,1)\not\cong(0,1)$: a homeomorphism restricts to a homeomorphism between the complements of a point and its image.

<a id="problem-3-3"></a>

**Problem 3.3 [Application: polygonal paths] ★**

A **segment** in a normed space $V$ is a path $t\mapsto(1-t)p+tq$, and a **polygonal path** is a finite concatenation of segments. A subset is **polygonally path-connected** if any two of its points are joined by a polygonal path inside it.

- **(a)** *(Export E13, first half.)* **Prove that an open connected subset $\Omega$ of $\mathbb R^n$, or more generally of a normed space, is polygonally path-connected.** Fix $a\in\Omega$ and let $P$ be the set of points of $\Omega$ joined to $a$ by a polygonal path in $\Omega$. Using that balls are convex, show that $P$ and $\Omega\setminus P$ are both open; since $a\in P$, connectedness gives $P=\Omega$.
- **(b)** In $\mathbb R^n$, show that the polygonal paths can be chosen with every segment parallel to a coordinate axis. Work with open cubes $\prod_k(c_k-r,c_k+r)$ in place of balls, and move one coordinate at a time. Why are Euclidean balls inconvenient here?
- **(c)** Show that both hypotheses of (a) are needed. The circle $S^1\subseteq\mathbb R^2$ is path-connected but contains no nondegenerate segment, and $\mathbb R^2\setminus\{(0,y):y\in\mathbb R\}$ is open but not connected.

<a id="problem-3-4"></a>

**Problem 3.4 [Core: compactness basics] ★**

- **(a)** Show that a subset $K\subseteq X$ is compact exactly when every cover of $K$ by open sets of $X$ has a finite subcover. Then prove: a closed subset of a compact space is compact; a continuous image of a compact space is compact; and a compact subset of a Hausdorff space is closed. For the last, first prove the *separation lemma*: in a Hausdorff space, a compact set $K$ and a point $x\notin K$ have disjoint open neighborhoods. Cover $K$ by all open sets $V$ for which some open $U\ni x$ is disjoint from $V$, take a finite subcover, and intersect the corresponding sets $U$; this avoids choosing a $U$ for every point of $K$. Extend the lemma to two disjoint compact sets.
- **(b)** Let $K$ be compact Hausdorff, $V\subseteq K$ open and $y\in V$. Show that there is an open set $O$ with $y\in O\subseteq\overline O\subseteq V$: apply the separation lemma to $y$ and the compact set $K\setminus V$.
- **(c)** Show that a continuous map from a compact space to a Hausdorff space is closed. Deduce that **a continuous bijection from a compact space onto a Hausdorff space is a homeomorphism.** Show that neither hypothesis can be dropped: use [1.3](#problem-1-3)(b), and the identity map from $[0,1]$ to $[0,1]$ with the indiscrete topology.
- **(d)** *(The extreme value theorem.)* Let $X$ be nonempty and compact and $f:X\to\mathbb R$ continuous. Show that $f(X)$ is closed and bounded (cover $\mathbb R$ by the intervals $(-n,n)$), and deduce that $f$ attains its maximum and minimum. Where did you use the completeness of $\mathbb R$?

<a id="problem-3-5"></a>

**Problem 3.5 [Core: the tube lemma, finite products, Heine–Borel] ★★**

- **(a)** *(The tube lemma.)* Let $K$ be compact, $x\in X$, and $W\subseteq X\times K$ open with $\{x\}\times K\subseteq W$. Show that some open $U\ni x$ satisfies $U\times K\subseteq W$. Cover $\{x\}\times K$ by the basic open sets $U'\times V\subseteq W$ with $x\in U'$, take finitely many that cover, and intersect their first factors.
- **(b)** Show that $X\times K$ is compact when $X$ and $K$ are compact. Given an open cover of $X\times K$, show that the open sets $U\subseteq X$ for which $U\times K$ is covered by finitely many members of the cover themselves cover $X$; this is where (a) enters. Deduce by induction that every finite product of compact spaces is compact.
- **(c)** Show that $[0,1]$ is compact by a supremum argument. For an open cover, let $s$ be the supremum of the $x\in[0,1]$ such that $[0,x]$ is covered by finitely many members. Show that $s=1$, and that $[0,1]$ itself is finitely covered.
- **(d)** *(Heine–Borel.)* Show that a subset of $\mathbb R^n$ is compact exactly when it is closed and bounded. For "compact implies closed and bounded", use [3.4](#problem-3-4)(a) and the cover by balls $B(0,k)$. For the converse, place the set inside a cube $[-M,M]^n$, which is compact by (b), (c) and [2.2](#problem-2-2)(a).

**Bridge: Lebesgue numbers on the interval.** Cover $[0,1]$ by $U_1=[0,\tfrac23)$ and $U_2=(\tfrac13,1]$. A set of diameter less than $\tfrac13$ either misses $[0,\tfrac13]$, and so lies in $U_2$, or meets it, and so lies in $[0,\tfrac23)=U_1$; so $\tfrac13$ is a Lebesgue number. No larger $\delta$ works, because $[\tfrac13,\tfrac23]$ has diameter $\tfrac13$ and lies in neither set. Now compute $f(x)=\max\bigl(d(x,[0,1]\setminus U_1),\,d(x,[0,1]\setminus U_2)\bigr)$: it is positive everywhere, with minimum $f(\tfrac12)=\tfrac16$. If $\operatorname{diam}S<\tfrac16$ and $x\in S$, then $S\subseteq B(x,\tfrac16)$, and this ball lies in whichever $U_i$ is at distance at least $\tfrac16$ from the complement. So the minimum of $f$ is a Lebesgue number, though not the best one. On $(0,1]$, by contrast, the cover $\{(1/n,1]\}$ has no Lebesgue number: the sets $(0,\delta/2)$ are small but lie in no member. Problem [3.6](#problem-3-6)(a) runs the computation with $f$ on any compact metric space.

<a id="problem-3-6"></a>

**Problem 3.6 [Core: compactness in metric spaces] ★★★**

Throughout, $(X,d)$ is a metric space.

- **(a)** *(The Lebesgue number lemma.)* Let $X$ be compact and $\mathcal U$ an open cover. Take a finite subcover $U_1,\dots,U_m$; if some $U_i=X$ there is nothing to prove. Otherwise put $f(x)=\max_id(x,X\setminus U_i)$. Show that $f$ is continuous (each $x\mapsto d(x,A)$ is 1-Lipschitz) and positive, so by [3.4](#problem-3-4)(d) it has a positive minimum $\delta$. Show that $\delta$ is a Lebesgue number for $\mathcal U$. (Compare the prerequisite problem in Section 12B of *Category Theory Through Problems*.)
- **(b)** *(Uniform continuity.)* Let $X$ be compact and $g:X\to Y$ a continuous map into a metric space. Show that $g$ is uniformly continuous: given $\varepsilon>0$, take a Lebesgue number for the cover $\{g^{-1}(B(y,\varepsilon/2)):y\in Y\}$.
- **(c)** *(Compact implies sequentially compact.)* Suppose a sequence $(x_n)$ in a compact $X$ has no convergent subsequence. Show that every point $x$ has a ball containing $x_n$ for only finitely many $n$. If every ball $B(x,1/k)$ contained $x_n$ for infinitely many $n$, choose $n_1<n_2<\cdots$ with $x_{n_k}\in B(x,1/k)$, each time taking the least admissible index. Then cover $X$ by *all* balls that contain $x_n$ for only finitely many $n$, and take a finite subcover. This route uses no choice.
- **(d)** *(Sequentially compact implies complete and totally bounded.)* Show that a Cauchy sequence with a convergent subsequence converges. If $X$ is not totally bounded, fix an $\varepsilon$ for which no finite family of $\varepsilon$-balls covers $X$, and build a sequence whose terms are pairwise at distance at least $\varepsilon$. *(Choice: dependent.)*
- **(e)** *(Back to compactness.)* First show that complete and totally bounded implies sequentially compact. For each $k$ fix a finite cover of $X$ by balls of radius $1/k$ *(Choice: countable)*; pass to nested subsequences, the $k$th lying in one ball of radius $1/k$; and show that the diagonal subsequence is Cauchy. Then show that sequentially compact implies compact. First prove that every open cover has a Lebesgue number: otherwise pick $x_n$ such that $B(x_n,1/n)$ lies in no member *(Choice: countable)*, and examine the limit of a convergent subsequence. Then cover $X$ by finitely many balls of radius $\delta/3$, using total boundedness from (d). Conclude: **for metric spaces, compact $\Leftrightarrow$ sequentially compact $\Leftrightarrow$ complete and totally bounded.**
- **(f)** *(What the metric bought.)* Make a table of the steps in (c)–(e), recording for each step whether it used no choice, countable choice or dependent choice, and where it used the metric: balls of radius $1/k$, a countable neighborhood base, or distances between terms. Problems [7.8](#problem-7-8) and [9.10](#problem-9-10) show that in general spaces neither implication holds: $[0,\omega_1)$ is sequentially compact but not compact, and $\beta\mathbb N$ is compact but not sequentially compact. Which of your steps fails in each of those spaces?

<a id="problem-3-7"></a>

**Problem 3.7 [Core: countability axioms] ★★**

- **(a)** Show that a second countable space is first countable, separable and Lindelöf. For separability, choose a point in each nonempty basic set. For the Lindelöf property, for each basic set that lies in some member of the cover, choose one such member. *(Choice: countable, in both.)* Show that metric spaces are first countable.
- **(b)** For metric spaces, show that second countability, separability and the Lindelöf property are equivalent. If $D$ is countable and dense, the balls $B(p,1/n)$ with $p\in D$ form a basis. If $X$ is Lindelöf, cover it by balls of radius $1/n$ for each $n$, take countable subcovers, and collect the centers. *(Choice: countable.)* Deduce that every subspace of $\mathbb R^n$ is second countable.
- **(c)** *(The Sorgenfrey line.)* Show that $\mathbb R_\ell$ ([1.1](#problem-1-1)(c)) is first countable and separable. Show that it is Lindelöf. Given a cover by basic sets $[a,b)$, show that the set $C$ of points not covered by the corresponding open intervals $(a,b)$ is countable: send $x\in C$ to a rational in $(x,b)$ for some $[x,b)$ in the cover containing $x$, and check that distinct points get distinct rationals. Then use that the open set $\bigcup(a,b)$ of $\mathbb R$ is Lindelöf by (b). *(Choice: countable.)* Show that $\mathbb R_\ell$ is not second countable: in any basis, every $x$ is the least element of some basis member contained in $[x,x+1)$, so the map "basis member $\mapsto$ its least element", defined on the members that have one, is onto $\mathbb R$. Conclude from (b) that $\mathbb R_\ell$ is not metrizable. Problems 11.2(d), 11.3 and 12.2 return to $\mathbb R_\ell$: it is normal, but its square is not.

<a id="problem-3-8"></a>

**Problem 3.8 [Application: recognizing quotients by compactness] ★★**

In each part, build a continuous surjection out of a compact space onto a Hausdorff space, check that it identifies exactly the required points, and conclude by [2.3](#problem-2-3)(b) and [3.4](#problem-3-4)(c) that the induced map from the quotient is a homeomorphism.

- **(a)** Let $[0,1]/\{0\sim1\}$ be the quotient identifying $0$ with $1$ and nothing else. Show that $e(t)=(\cos2\pi t,\sin2\pi t)$ induces a homeomorphism $[0,1]/\{0\sim1\}\cong S^1$. Compare [1.3](#problem-1-3)(b).
- **(b)** For $n\ge1$, show that $D^n/S^{n-1}\cong S^n$, using $x\mapsto\bigl(\sin(\pi|x|)\,x/|x|,\ \cos(\pi|x|)\bigr)$ for $x\ne0$ and $0\mapsto(0,\dots,0,1)$. Check continuity at $0$, and check that the map sends $S^{n-1}$ to the south pole and is injective on the open ball. Why must $n=0$ be excluded? ($D^0$ is a point and $S^{-1}=\varnothing$; compare the definition of $X/A$ in Chapter 2.)
- **(c)** Let $T$ be the quotient of the square $[0,1]^2$ by $(0,t)\sim(1,t)$ and $(s,0)\sim(s,1)$. Show that $T\cong S^1\times S^1$, using $(s,t)\mapsto(e(s),e(t))$. Which class contains the four corners?
- **(d)** Let $\mathbb{RP}^n$ be the quotient of $S^n$ by $x\sim-x$, with quotient map $q$. Show that $\mathbb{RP}^n$ is compact. Show that $q$ is open, and that $\mathbb{RP}^n$ is Hausdorff: for $[x]\ne[y]$, take $\varepsilon<\tfrac12\min(|x-y|,|x+y|)$ and compare the images of $B(x,\varepsilon)\cap S^n$ and $B(y,\varepsilon)\cap S^n$. Identifying $S^1$ with the unit complex numbers, show that $z\mapsto z^2$ induces $\mathbb{RP}^1\cong S^1$. (Problem 11.8(b) gives a second proof that $\mathbb{RP}^n$ is Hausdorff.)

<a id="problem-3-9"></a>

**Problem 3.9 [Core: cell complexes] ★★**

Write $\mathring D^n=D^n\setminus S^{n-1}$ for the open ball, $D^0$ for a point, and $S^{-1}=\varnothing$.

- **(a)** *(Attaching cells.)* For a continuous $\varphi:S^{n-1}\to X$, the space $X\cup_\varphi D^n$ ([2.5](#problem-2-5), with $A=S^{n-1}$ closed in $D^n$) is obtained by **attaching an $n$-cell** along $\varphi$. Attaching finitely many $n$-cells at once means forming $X\cup_\varphi\bigl(\bigsqcup_{j=1}^mD^n\bigr)$ along $\varphi:\bigsqcup_{j=1}^mS^{n-1}\to X$. A **finite CW complex** is a space $X$ with subspaces $\varnothing=X^{-1}\subseteq X^0\subseteq X^1\subseteq\cdots\subseteq X^N=X$, where each $X^k$ is obtained from $X^{k-1}$ by attaching finitely many $k$-cells. Show that $X^0$ is a finite discrete space, and that each $X^{k-1}$ is a closed subspace of $X^k$ ([2.5](#problem-2-5)(a)).
- **(b)** Show that every finite CW complex is compact: each $X^k$ is a quotient of $X^{k-1}\sqcup\bigsqcup_jD^k$, a finite disjoint union of compact spaces.
- **(c)** *(Characteristic maps and open cells.)* For each $k$-cell, the composite $\Phi:D^k\to X^{k-1}\sqcup\bigsqcup_jD^k\to X^k\subseteq X$ is its **characteristic map**, and $e=\Phi(\mathring D^k)$ is the **open cell**. Show that $\Phi$ maps $\mathring D^k$ homeomorphically onto $e$, that $e$ is open in $X^k$, and that $X$ is the disjoint union of its open cells as a set. Show that $\Phi(D^k)\subseteq\overline e$ ([1.3](#problem-1-3)(a)(iv)), with equality when $X$ is Hausdorff ([3.4](#problem-3-4)(a)), which by (e) is always the case.
- **(d)** *(Cell structures.)* Using (b), [3.4](#problem-3-4)(c) and [3.8](#problem-3-8), exhibit the following.
  - $S^n$ ($n\ge1$) with one $0$-cell and one $n$-cell: show that attaching $D^n$ to a point is the quotient $D^n/S^{n-1}$.
  - $S^1\times S^1$ with one $0$-cell, two $1$-cells $a,b$ and one $2$-cell. In the quotient $T$ of [3.8](#problem-3-8)(c), the image $X^1$ of the boundary of the square is the union of two circles meeting in one point. Show that $T$ is obtained from $X^1$ by attaching the square, which is homeomorphic to $D^2$, along the quotient map restricted to the boundary; the boundary word is $aba^{-1}b^{-1}$.
  - For $g\ge1$, the closed orientable surface $M_g$ of genus $g$, *defined* as the complex with one $0$-cell, $2g$ one-cells $a_1,b_1,\dots,a_g,b_g$ and one $2$-cell attached along the word $a_1b_1a_1^{-1}b_1^{-1}\cdots a_gb_ga_g^{-1}b_g^{-1}$. Write the attaching map explicitly, dividing $S^1$ into $4g$ arcs, and check that $g=1$ recovers the torus.
  - $\mathbb{RP}^n$ with one cell in each dimension $0,\dots,n$. The map $x\mapsto\bigl[x,\sqrt{1-|x|^2}\bigr]$ from $D^n$ to $\mathbb{RP}^n$ restricts on $S^{n-1}$ to the quotient map $S^{n-1}\to\mathbb{RP}^{n-1}$ followed by $[x]\mapsto[x,0]$. Show that it induces a homeomorphism $\mathbb{RP}^{n-1}\cup_qD^n\cong\mathbb{RP}^n$, where $q:S^{n-1}\to\mathbb{RP}^{n-1}$ is the quotient map. The key step is that every line through $0$ in $\mathbb R^{n+1}$ meets the closed upper hemisphere in exactly one point, unless it lies in the equator. Then induct on $n$, starting from the point $\mathbb{RP}^0$.
- **(e)** *(Hausdorff.)* A quotient of a compact Hausdorff space need not be Hausdorff: show that in $[0,1]/(0,1)$ the points $[0]$ and $[(0,1)]$ cannot be separated. Explain why $S^n$, $S^1\times S^1$ and $\mathbb{RP}^n$ are nevertheless Hausdorff, using (d) and [3.8](#problem-3-8). For $M_g$ with $g\ge2$ no such comparison is available, so prove directly that attaching finitely many $n$-cells to a Hausdorff space $X$ along $\varphi$ gives a Hausdorff space. By [2.3](#problem-2-3)(b) it is enough to separate two points by disjoint saturated open subsets of $X\sqcup\bigsqcup_jD^n$. Treat points in open cells with small balls. To separate two points of $X$, take disjoint open sets $O,O'\subseteq X$ around them and thicken each radially into the disks: add to $O$ the points $z$ with $|z|>\tfrac12$ and $z/|z|\in\varphi^{-1}(O)$. Deduce by induction on skeleta that every finite CW complex, $M_g$ included, is Hausdorff. (Problem 11.8(b) gives a second proof, through normality, and compares the two.)

<a id="exit-3"></a>

**Exit 3 [What sequences proved] ★★**

- **(a)** List the results of Chapters 1–3 whose proofs used sequences, for example [1.4](#problem-1-4)(b), [1.6](#problem-1-6)(a), [3.2](#problem-3-2)(b) and [3.6](#problem-3-6)(c)–(e). For each, decide whether the proof needed a metric, or only a countable neighborhood base at each point.
- **(b)** In a metric space, show that $x\in\overline A$ exactly when some sequence in $A$ converges to $x$. Locate the step that uses the neighborhood base $\{B(x,1/n)\}$, and the choice it makes. Problem [4.5](#problem-4-5) isolates exactly this hypothesis.
- **(c)** Give $\mathbb R$ the **cocountable topology**, whose open sets are $\varnothing$ and the complements of countable sets. Show that a sequence converges only if it is eventually constant, yet $2\in\overline{(0,1)}$. Conclude that no sequence detects this closure point, and that the identity map from this space to $\mathbb R$ with the discrete topology preserves limits of sequences without being continuous. Part II asks what replaces sequences when there is no countable neighborhood base.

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

**Core proof path for Part II.** [4.2](#problem-4-2), [4.3](#problem-4-3), [4.5](#problem-4-5); [5.4](#problem-5-4); [6.1](#problem-6-1), [6.2](#problem-6-2), [6.6](#problem-6-6), [6.7](#problem-6-7); [7.1](#problem-7-1), [7.3](#problem-7-3), [7.4](#problem-7-4); [8.1](#problem-8-1)–[8.3](#problem-8-3), [8.5](#problem-8-5), [8.6](#problem-8-6); [9.3](#problem-9-3), [9.6](#problem-9-6), [9.7](#problem-9-7), [9.9](#problem-9-9); [10.1](#problem-10-1), [10.2](#problem-10-2), [10.4](#problem-10-4). The chapters' Core proof paths also list the other Core problems, which supply the motivating example and the tools these use: [4.1](#problem-4-1), [5.1](#problem-5-1), [6.4](#problem-6-4), [6.5](#problem-6-5), [7.2](#problem-7-2) and [8.4](#problem-8-4). Each chapter's Core proof path says what these problems prove and what depends on them.

**Suggested routes.**

- *Full course (about one semester):* everything, with the toolkit and Chapters 1–3 assigned as review.
- *Short course (6–8 weeks):* Chapters 4–9, omitting [4.7](#problem-4-7), [5.5](#problem-5-5), [7.6](#problem-7-6), [7.8](#problem-7-8), [8.7](#problem-8-7)–[8.8](#problem-8-8), [9.2](#problem-9-2), [9.5](#problem-9-5), [9.8](#problem-9-8), [9.10](#problem-9-10)–[9.11](#problem-9-11). Keep at least one multiple-proof problem from each of Chapters 7 and 9 (for example [7.5](#problem-7-5), [7.10](#problem-7-10), [9.1](#problem-9-1) and [9.3](#problem-9-3)–[9.4](#problem-9-4)). Keep [6.7](#problem-6-7), which *Nets and Filters* omitted from its short course: it is a Core problem, and its part (a) is the net and filter half of export E12, which Part III and the analysis series use.
- *Self-study:* the toolkit and Part I as needed, then in order. After Problem [5.4](#problem-5-4), use filters as your default language and nets when indexing or selecting points helps.

**Conventions and notation.**

- The conventions of Part I hold throughout: a *neighborhood* of $x$ is any set containing an open set containing $x$, continuity and the Hausdorff property are as in Chapter 1, and compact spaces need not be Hausdorff.
- $\mathcal P(X)$ is the set of all subsets of $X$, and $\mathbf 1_F$ is the indicator function of $F$.
- **"Filter" always means proper filter** (defined in Chapter 5). A filter $\mathcal G$ **refines** (or is **finer than**) $\mathcal F$ if $\mathcal F\subseteq\mathcal G$; it is a **strict refinement** if $\mathcal F\subsetneq\mathcal G$.
- Subnets follow Kelley's convention, stated in Chapter 7.
- We work in ordinary set theory with the axiom of choice, but we flag where choice is used. *Nets and Filters* lists [T2](#toolkit-t2), [T1](#toolkit-t1), [T3](#toolkit-t3), [4.5](#problem-4-5), [7.7](#problem-7-7)(b), [8.3](#problem-8-3), [9.2](#problem-9-2), [9.3](#problem-9-3) and [10.2](#problem-10-2). This volume also flags the indirect uses: countable choice enters [4.1](#problem-4-1)(b), [4.4](#problem-4-4)(a), [4.6](#problem-4-6)(b), [4.7](#problem-4-7)(b) and [7.8](#problem-7-8)(b), (f) through the countable-union facts [T2](#toolkit-t2) and [T3](#toolkit-t3)(c), and enters [6.3](#problem-6-3)(d)–(e) directly and [10.3](#problem-10-3)(b) through [10.2](#problem-10-2); Zorn's lemma enters through the ultrafilter lemma wherever [8.3](#problem-8-3) is applied. Each use is tagged *(Choice: …)* in the text, as in Part I.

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

- **[4.1](#problem-4-1)**: In the cube $\{0,1\}^I$ with $I$ uncountable, a closure point that no sequence reaches but a net does. This is the example that motivates Part II; [4.4](#problem-4-4) and [4.5](#problem-4-5)(e) return to it, [9.8](#problem-9-8) embeds $\beta D$ in such a cube, and Chapter 12 uses it to show that uncountable products are not metrizable.
- **[4.2](#problem-4-2)**: Nets detect closure, and the net is built without choice, by indexing over all pairs (neighborhood, point). The closure arguments of [6.4](#problem-6-4), [7.5](#problem-7-5)(a) and [7.9](#problem-7-9) start here.
- **[4.3](#problem-4-3)**: Nets detect continuity. Used in the net proofs of [6.7](#problem-6-7)(d) and [9.9](#problem-9-9)(e).
- **[4.5](#problem-4-5)**: Sequences suffice exactly where neighborhood bases are countable. This explains which of Part I's sequence arguments were legitimate ([Exit 3](#exit-3)).
- **Three proofs:** none in this chapter. Problems [4.1](#problem-4-1), [4.4](#problem-4-4) and [4.6](#problem-4-6) are the counterexamples to which Chapters 7 and 9 return ([7.8](#problem-7-8), [9.10](#problem-9-10)).

*Question.* Can we approach a point by meeting any finite collection of requirements, even if no sequence can do it?

**Definitions.** A **preorder** is a reflexive, transitive relation. A nonempty preordered set $(D,\le)$ is **directed** if any two indices have a common upper bound. A **net** in $X$ is a function $D\to X$, written $(x_d)_{d\in D}$. It is **eventually in** $B$ if some $d_0$ satisfies $x_d\in B$ for every $d\ge d_0$. It **converges** to $p$ if it is eventually in every neighborhood of $p$. A sequence is a net indexed by $\mathbb N$ in its usual order.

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

In the proofs of [4.2](#problem-4-2) and [4.3](#problem-4-3), list the sets each net was shown to be eventually in, and check that the proofs used nothing else about the nets, just as the sequence argument of [Exit 3](#exit-3)(b) tested its sequence only against the balls $B(x,1/n)$; Chapter 5 shows that this record is exactly the information a net carries.

<a id="chapter-5"></a>

# Chapter 5. The information a net carries

## Core proof path

- **[5.1](#problem-5-1)**: Filter bases generate filters, and the tails of a net generate its tail filter. Most filters in this part are given by a base: neighborhood filters by a neighborhood base (Chapter 1), and the filters built in [6.4](#problem-6-4), [7.1](#problem-7-1)(c), [7.4](#problem-7-4) and [7.5](#problem-7-5)(b).
- **[5.4](#problem-5-4)**: Every filter is exactly a tail filter. With [5.1](#problem-5-1), which attaches a tail filter to every net, this is the net–filter correspondence: every later theorem can be stated in either language, and Chapters 6–8 translate freely between them.
- **Three proofs:** none in this chapter. Problems [5.2](#problem-5-2) and [5.3](#problem-5-3) calibrate the correspondence: different nets can have the same filter, and the same limits do not force the same filter. Problem [5.5](#problem-5-5) shows why the filter side is the one that forms a set.

*Question.* Two nets can look different and still "do the same thing". What exactly is the thing they do?

**Definitions.** A **filter** on $X$ is a family $\mathcal F$ of subsets of $X$ that contains $X$, does not contain $\varnothing$, is upward closed (if $B\in\mathcal F$ and $B\subseteq C\subseteq X$ then $C\in\mathcal F$), and is closed under finite intersections. (Elsewhere these are called *proper* filters; note that there are no filters on the empty set.) A **filter base** is a nonempty family of nonempty subsets in which any two members contain a third member in their intersection. The **tail** of a net at $d$ is the set $T_d=\{x_e:e\ge d\}$. The **tail filter** of a net consists of the subsets it is eventually in.

**Examples.** For nonempty $B\subseteq X$, the supersets of $B$ form a filter, the **principal filter** of $B$. On an infinite set, the subsets with finite complement form the **cofinite filter**; on $\mathbb N$ it is also called the **Fréchet filter**.

<a id="problem-5-1"></a>

**Problem 5.1 [Core: bases and tails] ★**

- **(a)** Prove that the supersets of the members of a filter base form a filter, the smallest one containing the base. We say the base **generates** it.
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

**Problem 5.5 [Extension: a set's worth of nets] ★★**

- **(a)** Show that every filter on $X$ is the tail filter of a net whose index set is a subset of $\mathcal P(X)\times X$.
- **(b)** Deduce that the classes of nets with equal tail filters correspond bijectively to the filters on $X$, which form a subset of $\mathcal P(\mathcal P(X))$.
- **(c)** Let $X\ne\varnothing$. For an arbitrary nonempty set $S$, preorder $S$ by declaring $s\le t$ for all $s,t$. Use constant nets indexed this way to show that there is no set containing all nets in $X$.

**Checkpoint.** Filters record exactly the eventual-membership behavior of nets, and no more. Fill in the dictionary rows settled by [5.1](#problem-5-1) and [5.4](#problem-5-4). Refining this information means adding sets to a filter. How could the topology itself be encoded this way?

<a id="exit-5"></a>

**Exit 5 [The neighborhood filter as a tail filter] ★**

For a point $p$ of a space, check that the neighborhoods of $p$ form a filter and that a neighborhood base at $p$ in the sense of Chapter 1 is exactly a filter base generating it ([5.1](#problem-5-1)), write down the net of [5.4](#problem-5-4) whose tail filter it is, and compare that net with the net of [4.2](#problem-4-2)(b) for $A=X$; Chapter 6 makes this filter the basic object.

<a id="chapter-6"></a>

# Chapter 6. Topology in filter language

## Core proof path

- **[6.1](#problem-6-1)**: Neighborhood filters recover the topology, and a net converges exactly when its tail filter does. From here on, convergence can be checked in either language.
- **[6.2](#problem-6-2)**: Pushforward of filters, and continuity as preservation of filter convergence. Every argument that moves a filter along a map (Chapters 7–9) uses it.
- **[6.4](#problem-6-4)**: A point is in the closure of $A$ exactly when some filter containing $A$ converges to it: the filter form of [4.2](#problem-4-2), starting from [1.2](#problem-1-2)(a). The same construction, intersecting a set with the neighborhoods of a point, builds the refinement in [7.1](#problem-7-1)(c) and the filter in [7.5](#problem-7-5)(b).
- **[6.5](#problem-6-5)**: A space is Hausdorff exactly when filter limits are unique. The net and filter proofs of [7.9](#problem-7-9) and the uniqueness argument of [9.9](#problem-9-9)(e) use the Hausdorff property in this form, in place of the disjoint neighborhoods of [1.6](#problem-1-6).
- **[6.6](#problem-6-6)**: A filter converges in a product exactly when its coordinate pushforwards do. This is the step in the closed-projection proofs ([7.5](#problem-7-5)) and in Tychonoff's theorem ([9.3](#problem-9-3), [9.4](#problem-9-4)) where the finiteness of basic open sets is spent. Part (e) tests it on the Hilbert cube $[0,1]^{\mathbb N}$, to which Chapter 12 returns.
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
- **(e)** *(The Hilbert cube.)* Let $Q=[0,1]^{\mathbb N}$ with the product topology. Use (a)–(b) to show that a sequence $(x^{(k)})_{k\in\mathbb N}$ in $Q$ converges to $x$ exactly when $x^{(k)}_n\to x_n$ for every $n$. Let $e^{(k)}$ be the point whose $k$th coordinate is $1$ and whose other coordinates are $0$. Show that $e^{(k)}\to0$ in $Q$, although $\sup_n|e^{(k)}_n|=1$ for every $k$, and although no $e^{(k)}$ lies in the box-open set $\prod_n[0,\tfrac12)$. So convergence in $Q$ is neither uniform convergence of the coordinates nor convergence in the box topology; compare (d). Finally, show that the sets $\{y\in Q:|y_n-x_n|<1/N\text{ for all }n\le N\}$, for $N\in\mathbb N$, form a countable neighborhood base at $x$, so that sequences suffice in $Q$ ([4.5](#problem-4-5)). Contrast this with the uncountable cube of [4.1](#problem-4-1) and [4.5](#problem-4-5)(e). (Chapter 12 returns to $Q$: Problem 12.1 shows that it is metrizable, and Problem 12.4 proves that it is compact in two ways, by Tychonoff's theorem and by a diagonal argument with sequences.)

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

In $\mathbb R$, show that the tail filter of the sequence $0,1,0,1,\dots$ converges to no point, but that it is refined by a filter converging to $0$ and by another converging to $1$ (compare its subsequences of odd and of even terms, and the subsequence arguments of [3.6](#problem-3-6)(c)); Chapter 7 calls $0$ and $1$ its cluster points.

<a id="chapter-7"></a>

# Chapter 7. Clustering, subnets, and compactness

## Core proof path

- **[7.1](#problem-7-1)**: A cluster point is a point to which some refinement converges. This turns every compactness argument into a search for a refinement.
- **[7.2](#problem-7-2)**: A cluster point of a net is the limit of a subnet, built without choice from the triples $(d,U,e)$. Problem [7.4](#problem-7-4)(c) uses it for the net face of compactness, and [7.3](#problem-7-3) extends the triple construction from neighborhood filters to arbitrary refinements.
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

Find all filters on the two-point set $\{0,1\}$, mark those that admit no strict refinement, and find the limits of each in the discrete topology; Chapter 8 calls the marked filters ultrafilters and shows that on an infinite set they need not be principal, and Section [9B](#section-9b) and Chapter 15 make the nonprincipal ones on $\mathbb N$ into the new points of $\beta\mathbb N$.

<a id="chapter-8"></a>

# Chapter 8. Ultrafilters and universal nets

## Core proof path

- **[8.1](#problem-8-1)**: The dichotomy: an ultrafilter contains each set or its complement.
- **[8.2](#problem-8-2)**: Pushforwards of ultrafilters are ultrafilters, universal nets are the nets with ultrafilter tails, and cluster points of ultrafilters are limits.
- **[8.3](#problem-8-3)**: The ultrafilter lemma, from Zorn's lemma. Every use of maximality in Chapters 8–9 goes through it.
- **[8.4](#problem-8-4)**: A filter is the intersection of the ultrafilters containing it, so convergence, clustering and the topology itself can be read from ultrafilters alone. Part (e) is the ultrafilter form of [6.1](#problem-6-1)(d), and part (d) is the step behind [8.5](#problem-8-5)(b), where a cluster point of a filter is found as the limit of an ultrafilter refining it.
- **[8.5](#problem-8-5)**: A space is compact exactly when every ultrafilter converges. This is the form of compactness used in Tychonoff's theorem ([9.3](#problem-9-3)) and for $\beta D$ ([9.7](#problem-9-7)).
- **[8.6](#problem-8-6)**: Every net has a universal subnet, proved by passing through ultrafilters. With [7.3](#problem-7-3), this carries the main argument of Part II.
- **Two proofs:** none labeled in this chapter. Part [8.2](#problem-8-2)(c) proves twice that a cluster point of an ultrafilter is a limit, by refinement and by the dichotomy, and [8.6](#problem-8-6)(c) asks what a proof with nets alone would need.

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

Call $\mu:\mathcal P(X)\to\{0,1\}$ a **two-valued measure** if $\mu(X)=1$ and $\mu(A\cup B)=\mu(A)+\mu(B)$ whenever $A\cap B=\varnothing$.

- **(a)** Show that $\mathcal U\mapsto\mu_{\mathcal U}$, with $\mu_{\mathcal U}(A)=1$ exactly when $A\in\mathcal U$, is a bijection from ultrafilters on $X$ to two-valued measures on $X$.
- **(b)** Which measures correspond to principal ultrafilters? Show that a nonprincipal ultrafilter on $\mathbb N$ gives a measure that is not countably additive.

<a id="problem-8-8"></a>

**Problem 8.8 [Transfer: ultralimits] ★★★**

Let $\mathcal U$ be a nonprincipal ultrafilter on $\mathbb N$ ([8.3](#problem-8-3)(b)), and let $x=(x_n)$ be a real sequence. Say that $L$ is the **$\mathcal U$-limit** of $x$, written $\lim_{\mathcal U}x_n=L$, if $\{n:|x_n-L|<\varepsilon\}\in\mathcal U$ for every $\varepsilon>0$; equivalently, $x_*\mathcal U\to L$. *(Choice: Zorn, through [8.3](#problem-8-3)(b), for the existence of $\mathcal U$; once $\mathcal U$ is given, parts (a)–(d) use no choice.)*

- **(a)** Show that every bounded sequence has exactly one $\mathcal U$-limit.
- **(b)** Show that if $x_n\to L$ in the usual sense, then $\lim_{\mathcal U}x_n=L$.
- **(c)** Show that $\lim_{\mathcal U}$ is linear, multiplicative and order-preserving on bounded sequences.
- **(d)** Compute $\lim_{\mathcal U}(-1)^n$ in terms of $\mathcal U$. Is $\lim_{\mathcal U}$ invariant under the shift $x_n\mapsto x_{n+1}$?
- **(e)** *(Harder.)* For a bounded sequence $x$, show that $c$ is the limit of some subsequence of $x$ exactly when $c=\lim_{\mathcal U}x_n$ for some nonprincipal ultrafilter $\mathcal U$. *(Choice: Zorn, through [8.3](#problem-8-3).)*

**Checkpoint.** Ultrafilters turn compactness from a statement about the *existence* of cluster points into a statement about *limits*. Fill in the rows for universal nets. Note how [8.6](#problem-8-6) had to borrow from filters. The two sections of Chapter 9 use ultrafilters in two different ways.

<a id="exit-8"></a>

**Exit 8 [A product of two compact spaces, by ultrafilters] ★**

Using [8.5](#problem-8-5) and [6.6](#problem-6-6), prove again that $X\times K$ is compact when $X$ and $K$ are compact, without the tube lemma of [3.5](#problem-3-5)(a)–(b), and compare the two proofs; Problem [9.3](#problem-9-3) runs the same argument for arbitrary products.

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

**Definitions.** Recall bases ([1.1](#problem-1-1)), dense sets (Chapter 1) and embeddings (Chapter 2); a **dense embedding** is an embedding with dense image. By the basis criterion [1.1](#problem-1-1)(a), a family covering the space, in which the intersection of any two members is a union of members, is a basis for the topology of all such unions. A set is **clopen** if it is both open and closed.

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
- **(d)** Conclude that $(\beta D,\iota)$ is a Stone–Čech compactification of $D$. *(Choice: Zorn, through [9.7](#problem-9-7).)*
- **(e)** Reprove the uniqueness in (c) with nets: show that every point of $\beta D$ is the limit of a net of principal ultrafilters, and use [4.3](#problem-4-3) and [6.5](#problem-6-5). Compare this with the traditional density argument in (c).

<a id="problem-9-10"></a>

**Problem 9.10 [Transfer: compact but not sequentially compact] ★★**

Write $e_n$ for the principal ultrafilter at $n\in\mathbb N$.

- **(a)** Show that the sequence $(e_n)$ in $\beta\mathbb N$ has no convergent subsequence.
- **(b)** Explain why $(e_n)$ nevertheless has a convergent subnet, and why its limit cannot be any $e_m$. Compare with [7.8](#problem-7-8): sequential compactness and compactness are independent of each other. *(Choice: Zorn, through [9.7](#problem-9-7).)*

<a id="problem-9-11"></a>

**Problem 9.11 [Transfer: ultralimits as extensions] ★★★**

- **(a)** For a bounded sequence $x:\mathbb N\to[-M,M]$ and $\mathcal U\in\beta\mathbb N$, show that $\bar x(\mathcal U)=\lim_{\mathcal U}x_n$ when $\mathcal U$ is nonprincipal, in the notation of [8.8](#problem-8-8) and [9.9](#problem-9-9).
- **(b)** *(Harder.)* Show that $x\mapsto\bar x$ is a bijection from bounded real sequences to continuous real functions on $\beta\mathbb N$ that preserves sums and products. *(Choice: Zorn, through [9.7](#problem-9-7).)*

**Checkpoint.** You have used filters in three distinct roles: to encode what nets eventually do, to characterize compactness, and to construct the points of a compact space. The last chapter shows that filters also reach beyond topology.

<a id="exit-9"></a>

**Exit 9 [Three roles of filters] ★**

For each of the three roles of filters named in the Checkpoint, name the first problem of Chapters 5–9 in which filters play that role, and say what new role Chapter 10 gives them; the third role returns in Chapter 15, where the Stone–Čech compactification of every Tychonoff space is built and compared with $\beta D$.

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

Let $f:[a,b]\to\mathbb R$ be continuous. A **tagged partition** $P$ consists of points $a=t_0<t_1<\dots<t_n=b$ and tags $s_k\in[t_{k-1},t_k]$, with **Riemann sum** $S(P)=\sum_kf(s_k)(t_k-t_{k-1})$ and **mesh** $\max_k(t_k-t_{k-1})$.

- **(a)** Preorder tagged partitions by $P\le Q$ when every point of $P$ is a point of $Q$, ignoring tags. Show that this preorder is directed but not a partial order.
- **(b)** Show that the net $(S(P))$ is Cauchy, and deduce from [10.2](#problem-10-2) that it converges. This limit is the Riemann integral. *(Choice: countable, through [10.2](#problem-10-2).)*
- **(c)** Preorder tagged partitions instead by $P\le' Q$ when $\operatorname{mesh}(Q)\le\operatorname{mesh}(P)$. Show that this is also directed, and that the resulting net of Riemann sums converges to the same limit.

**Convergence spaces.** A **convergence** on a set $X$ is a relation $\mathcal F\to p$ between filters on $X$ and points of $X$ such that (i) the principal ultrafilter at $p$ converges to $p$, and (ii) if $\mathcal F\to p$ and $\mathcal G$ refines $\mathcal F$, then $\mathcal G\to p$. A convergence is **topological** if it is the filter convergence of some topology.

<a id="problem-10-4"></a>

**Problem 10.4 [Core: from convergence to topology] ★★**

Given a convergence, call $U\subseteq X$ **open** if $U\in\mathcal F$ whenever $\mathcal F\to p$ for some $p\in U$.

- **(a)** Show that the convergence of a topology satisfies (i) and (ii), and also (iii): if $\mathcal F\to p$ and $\mathcal G\to p$, then $\mathcal F\cap\mathcal G\to p$.
- **(b)** Show that the open sets of a convergence form a topology $\tau$, and that $\mathcal F\to p$ implies $\mathcal F\to p$ in $\tau$.
- **(c)** Show that a convergence is topological exactly when it coincides with the convergence of $\tau$, and that $\tau$ is then the only topology producing it. Compare with [4.4](#problem-4-4) and [6.1](#problem-6-1).

**Background: null sets.** Problem [10.5](#problem-10-5) needs only the following, which Analysis Book I develops into Lebesgue measure. A set $N\subseteq[0,1]$ is **null** if for every $\varepsilon>0$ it is covered by countably many intervals of total length less than $\varepsilon$. A sequence of functions on $[0,1]$ converges **almost everywhere** to $f$ if it converges to $f$ at every point outside some null set. You will also need that $[0,1]$ itself is not null. To prove it, suppose countably many intervals of total length $\lambda<1$ cover $[0,1]$. Enlarge them to open intervals of total length still less than $1$, use the compactness of $[0,1]$ ([3.5](#problem-3-5)(c)) to pass to a finite subcover, and show that finitely many open intervals covering $[0,1]$ have total length greater than $1$: follow a chain of overlapping intervals from $0$ to beyond $1$. In (c), "measurable" may be read with Lebesgue's definition, but the argument works for any set of functions $[0,1]\to\mathbb R$ that contains the indicator functions of intervals and the zero function.

<a id="problem-10-5"></a>

**Problem 10.5 [Extension: almost-everywhere convergence is not topological] ★★★**

This problem uses Lebesgue measure on $[0,1]$, through null sets as described above.

- **(a)** In any topological space, show that if every subsequence of $(x_n)$ has a further subsequence converging to $x$, then $x_n\to x$.
- **(b)** List the intervals $[k2^{-m},(k+1)2^{-m}]$, for $m\ge0$ and $0\le k<2^m$, in order of $m$ and then $k$, and let $f_n$ be the indicator of the $n$th interval (the "typewriter" sequence). Show that $(f_n(t))$ converges for no $t\in[0,1]$, but that every subsequence of $(f_n)$ has a further subsequence converging to $0$ almost everywhere.
- **(c)** Conclude that there is no topology on the set of measurable functions $[0,1]\to\mathbb R$ in which a sequence converges to $f$ exactly when it converges to $f$ almost everywhere. Apply (a) to $(f_n)$ and the limit $0$, and use that $[0,1]$ is not null (Background).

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

For a metric space $(X,\rho)$, call $B\subseteq X$ **$\varepsilon$-small** if $B\times B\subseteq\{(x,y):\rho(x,y)<\varepsilon\}$, and show that a filter is Cauchy ([10.1](#problem-10-1)) exactly when it contains an $\varepsilon$-small set for every $\varepsilon>0$; this is the form in which Chapter 16 defines Cauchy filters in uniform spaces, with the sets $\{\rho<\varepsilon\}$ replaced by entourages.
