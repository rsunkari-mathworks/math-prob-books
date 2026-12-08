<a id="chapter-0"></a>

# Opening toolkit. Sets, choice, and well-ordering

**Starting point.** This volume assumes proofs, sets and functions, real analysis ($\varepsilon$–$\delta$ arguments and the completeness of $\mathbb R$), metric spaces and elementary linear algebra. We work in ordinary set theory with the axiom of choice, which we take as an axiom in the two equivalent forms stated below. Part II compares proofs by what they need, so **every use of choice is flagged** by a tag such as *(Choice: countable.)*, naming the form used:

- *countable choice*: every sequence $A_1,A_2,\dots$ of nonempty sets has a choice function $n\mapsto a_n\in A_n$;
- *dependent choice*: if $R$ is a relation on a nonempty set $S$ and every $x\in S$ has some $y$ with $x\,R\,y$, then for every $x_1\in S$ there is a sequence $(x_n)$ with $x_n\,R\,x_{n+1}$ for all $n$;
- *Zorn* or *well-ordering*: the two theorems below.

Countable and dependent choice follow from either theorem below. We name them separately because many arguments need no more.

**Definitions.** A *partial order* on a set $P$ is a reflexive, transitive and antisymmetric relation $\le$; it is *total* if any two elements are comparable. A *chain* is a totally ordered subset of $P$; the empty set is a chain. An *upper bound* of $S\subseteq P$ is a $u\in P$ with $s\le u$ for all $s\in S$, and it is a *strict* upper bound if $s<u$ for all $s\in S$. A *supremum* of $S$ is a least upper bound. An element $m$ is *maximal* if no $x$ satisfies $x>m$. A *well-order* is a total order in which every nonempty subset has a least element. A set $A$ is *countable* if there is an injection $A\to\mathbb N$, so finite sets are countable; Toolkit problem [T2](#toolkit-t2)(b) shows that a nonempty set is countable exactly when it is the image of $\mathbb N$.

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

- **(a)** In a well-ordered set, show that every element $x$ that is not greatest has an *immediate successor* $x+1$, the least element of $\{y:y>x\}$. Show that there is no infinite strictly decreasing sequence $x_1>x_2>\cdots$.
- **(b)** Well-order an uncountable set, such as $\mathbb R$, to obtain an uncountable well-ordered set $W$. *(Choice: well-ordering.)* Construct an uncountable well-ordered set $\Omega$ in which every proper initial segment $\{x\in\Omega:x<w\}$ is countable. If $W$ does not already have this property, let $w_0$ be the least element of $W$ whose initial segment is uncountable, and take $\Omega=\{x\in W:x<w_0\}$. Check both required properties.
- **(c)** Show that $\Omega$ has no greatest element. Show that every countable subset $C\subseteq\Omega$ has a strict upper bound and a supremum in $\Omega$. For the upper bound, show that $\bigcup_{c\in C}\{x:x\le c\}$ is a countable union of countable sets ([T2](#toolkit-t2)), so it is not all of $\Omega$. For the supremum, take the least upper bound, which exists because the set of upper bounds is nonempty. What are the strict upper bound and the supremum of $C=\varnothing$? *(Choice: countable, through T2.)*
- **(d)** Write $[0,\omega_1)$ for $\Omega$ and $0$ for its least element, and let $[0,\omega_1]=[0,\omega_1)\cup\{\omega_1\}$, where $\omega_1$ is a new greatest element. Show that $[0,\omega_1]$ is well-ordered, that the successor of an element of $[0,\omega_1)$ lies in $[0,\omega_1)$, and that $\omega_1$ is not the supremum of any countable subset of $[0,\omega_1)$.

**Checkpoint.** Problem [1.5](#problem-1-5) gives $[0,\omega_1)$ and $[0,\omega_1]$ their order topologies. Note that $[0,\omega_1)$ is "long" in a precise sense: no countable subset reaches its end. This is the feature that sequences cannot see (Problems 4.6 and 7.8).

<a id="chapter-1"></a>

# Chapter 1. Topologies and continuous maps

## Core proof path

- **[1.1](#problem-1-1)**: Generate topologies from bases and subbases, and compare two topologies through their bases. Every later topology (metric, order, product, initial, quotient) is built or compared this way.
- **[1.2](#problem-1-2)**: Describe the closure through neighborhoods. The net and filter descriptions of closure in Chapters 4 and 6 (4.2, 6.4) start from 1.2(a).
- **[1.3](#problem-1-3)**: Prove the equivalent forms of continuity and the pasting lemma. Testing continuity on a subbasis is the key step in the universal property of initial topologies ([2.1](#problem-2-1)); the pasting lemma is used for paths ([3.2](#problem-3-2)) and gluing ([2.5](#problem-2-5)).
- **[1.5](#problem-1-5)**: Build order topologies, used for $\mathbb R$ and for the long line $[0,\omega_1]$ of Part II.
- **[1.6](#problem-1-6)**: Separate points: T1 and Hausdorff spaces, unique limits, and the closed diagonal.
- **Two proofs:** none in this chapter. The neighborhood descriptions of closure and continuity in 1.2 and 1.3 are what Chapters 4–6 translate into nets and filters.

**Definitions.** A *topology* on a set $X$ is a family $\tau$ of subsets of $X$, the *open sets*, that contains $\varnothing$ and $X$ and is closed under arbitrary unions and finite intersections. A set is *closed* if its complement is open. If $\tau\subseteq\tau'$, then $\tau$ is *coarser* than $\tau'$ and $\tau'$ is *finer* than $\tau$. The *discrete* topology (all subsets) is the finest topology on $X$, and the *indiscrete* topology $\{\varnothing,X\}$ is the coarsest. On an infinite set, the *cofinite* topology consists of $\varnothing$ and the sets with finite complement. A *basis* for $\tau$ is a family $\mathcal B\subseteq\tau$ such that every open set is a union of members of $\mathcal B$; a *subbasis* is a family $\mathcal S\subseteq\tau$ whose finite intersections form a basis (Problem [1.1](#problem-1-1)(b)). A *neighborhood* of $x$ is any set containing an open set containing $x$. A family $\mathcal V$ of neighborhoods of $x$ is a *neighborhood base at $x$* if every neighborhood of $x$ contains a member of $\mathcal V$. For $A\subseteq X$, the *closure* $\overline A$ is the intersection of all closed sets containing $A$; the *interior* $\operatorname{int}A$ is the union of all open sets contained in $A$; the *boundary* is $\partial A=\overline A\setminus\operatorname{int}A$; and $A$ is *dense* if $\overline A=X$. The *subspace topology* on $A\subseteq X$ is $\{U\cap A:U\text{ open in }X\}$; subsets of a space carry it unless we say otherwise (Problem [2.1](#problem-2-1)(d) identifies it as an initial topology). A point $x$ is *isolated* if $\{x\}$ is open. A map $f:X\to Y$ is *continuous* if $f^{-1}(V)$ is open for every open $V\subseteq Y$, and *continuous at $x$* if $f^{-1}(W)$ is a neighborhood of $x$ for every neighborhood $W$ of $f(x)$. A *homeomorphism* is a continuous bijection whose inverse is continuous; we write $X\cong Y$. A sequence $(x_n)$ *converges* to $x$, written $x_n\to x$, if for every neighborhood $V$ of $x$ there is an $N$ with $x_n\in V$ for all $n\ge N$. A space is *T1* if every singleton is closed, and *Hausdorff* if distinct points have disjoint open neighborhoods. In a metric space $(X,d)$, the *open ball* is $B(x,r)=\{y:d(x,y)<r\}$ and the *closed ball* is $\overline B(x,r)=\{y:d(x,y)\le r\}$, which in general is not the closure of $B(x,r)$ (Problem [1.4](#problem-1-4)). The *metric topology* consists of the sets $U$ such that each $x\in U$ has some $B(x,r)\subseteq U$, and a space is *metrizable* if its topology is the metric topology of some metric. A *normed space* is a real vector space with a norm $\|\cdot\|$, viewed as a metric space with $d(x,y)=\|x-y\|$; $\mathbb R^n$ carries the Euclidean norm unless we say otherwise. The *Sorgenfrey line* $\mathbb R_\ell$ is defined in [1.1](#problem-1-1)(c), and the *order topology* in [1.5](#problem-1-5).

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
- **(d)** Call two metrics on $X$ *equivalent* if they induce the same topology. Using [1.1](#problem-1-1)(c), show that $d$ and $d'$ are equivalent exactly when every $d$-ball about a point $x$ contains a $d'$-ball about $x$, and conversely. Show that $\min(d,1)$ is equivalent to $d$, and that on $\mathbb R$ the metric $|\arctan x-\arctan y|$ is equivalent to $|x-y|$. Then show that an equivalent metric can change boundedness, completeness and the closed balls themselves: for $\min(d,1)$ the closed ball $\overline B(x,1)$ is all of $X$, and $\mathbb R$ is not complete for the arctangent metric. Conclude that $\overline B(x,r)$ is a metric notion, not a topological one.

<a id="problem-1-5"></a>

**Problem 1.5 [Core: order topologies] ★**

Let $(L,\le)$ be a totally ordered set. Write $(a,b)=\{x:a<x<b\}$, $(\leftarrow,b)=\{x:x<b\}$ and $(a,\to)=\{x:x>a\}$, and use $[a,b)$, $(a,c]$ and so on in the usual way. The **order topology** on $L$ is the topology with subbasis the *open rays* $(\leftarrow,b)$ and $(a,\to)$, for $a,b\in L$.

- **(a)** Show that $L$, the open rays and the open intervals $(a,b)$ form a basis for the order topology ([1.1](#problem-1-1)(b)). Show that the order topology is Hausdorff: for $x<y$, separate them by rays, distinguishing whether or not some $z$ satisfies $x<z<y$. If $L$ has a least element $0$, then $(\leftarrow,b)=[0,b)$, so the basis consists of $L$ and the sets $[0,b)$, $(a,b)$ and $(a,\to)$.
- **(b)** Now let $L$ be well-ordered, with least element $0$. Using successors ([T3](#toolkit-t3)(a)), and treating a greatest element separately, show that $\{0\}$ and every $(a,c]$ with $a<c$ are open. Show that for $c>0$ the sets $(a,c]$ with $a<c$ form a neighborhood base at $c$.
- **(c)** Show that the order topology on $\mathbb R$ is its metric topology.
- **(d)** Let $m\in L$ and let $M=\{x\in L:x<m\}$ be an initial segment. Show that the subspace topology on $M$ equals the order topology of $M$ with its own order. Apply this to $[0,\omega_1)\subseteq[0,\omega_1]$ ([T3](#toolkit-t3)(d)). Show that the two topologies differ on the subset $[0,1)\cup\{2\}$ of $\mathbb R$.

<a id="problem-1-6"></a>

**Problem 1.6 [Core: T1 and Hausdorff] ★**

- **(a)** Show that Hausdorff spaces are T1 and that metric spaces are Hausdorff. Show that a sequence in a Hausdorff space has at most one limit. In the indiscrete topology on a set with at least two points, find all limits of a constant sequence.
- **(b)** Show that $X$ is T1 exactly when for any two distinct points $x,y$ some open set contains $x$ but not $y$. Show that a finite T1 space is discrete.
- **(c)** Show that the cofinite topology on an infinite set is T1 but not Hausdorff: any two nonempty open sets meet. (Problem 6.5(c) shows that in this space a sequence of distinct points converges to every point.)
- **(d)** Give $X\times X$ the product topology, whose basis is the sets $U\times V$ with $U,V$ open in $X$ (a basis by [1.1](#problem-1-1)(a); Problem [2.2](#problem-2-2) develops products in general). Show that $X$ is Hausdorff exactly when the diagonal $\Delta=\{(x,x):x\in X\}$ is closed in $X\times X$. The key step: $U\times V$ misses $\Delta$ exactly when $U\cap V=\varnothing$.

<a id="exit-1"></a>

**Exit 1 [What a continuous bijection preserves] ★★**

- **(a)** Let $f:X\to Y$ be a continuous bijection. Transport the topology of $Y$ to $X$ along $f$, and show that it is coarser than the topology of $X$; show that $f$ is a homeomorphism exactly when the two topologies coincide. So the question "what does a continuous bijection preserve?" becomes "which properties pass from a topology to a finer one, and which to a coarser one?"
- **(b)** For each of the following properties, decide whether it passes to finer topologies on the same set, to coarser ones, to both, or to neither, and give a counterexample for each failure: T1; Hausdorff; discrete; indiscrete; "the subset $A$ is dense"; "the sequence $(x_n)$ converges to $x$"; "the point $x$ is isolated". Which of them are preserved by homeomorphisms?
- **(c)** Some properties of a metric space are not preserved even by homeomorphisms. Show this for boundedness and completeness, using $(0,1)\cong\mathbb R$, and for the equality $\overline{B(x,r)}=\overline B(x,r)$, using [1.4](#problem-1-4)(b) and (d). Which notions of this chapter are *topological*, that is, defined from the open sets alone?

<a id="chapter-2"></a>

# Chapter 2. Making new spaces

## Core proof path

- **[2.1](#problem-2-1)**: Construct initial topologies and prove their universal property: a map *into* $X$ is continuous exactly when its composites are. This is export E12 (first half); Analysis Book III builds the weak and weak-* topologies on it, and 6.7 adds the net and filter half.
- **[2.2](#problem-2-2)**: Specialize to products: the finite-coordinate basis, open projections, maps into products, and the failure of the box topology. Chapters 4, 6 and 9 rest on this description.
- **[2.3](#problem-2-3)**: Construct final topologies and quotient maps: a map *out of* $Y$ is continuous exactly when its composites are. Recognize quotient maps by openness or closedness.
- **[2.5](#problem-2-5)**: Glue spaces along a closed subspace, as a pushout. Cell complexes ([3.9](#problem-3-9)) are built by repeated gluing.
- **Two proofs:** none in this chapter. The universal property 2.1(b) is proved again with filters and with nets in 6.7, as a Three proofs problem; compare the traditional proof here.

**Definitions.** Let $X$ be a set. Given maps $f_i:X\to Y_i$ ($i\in I$) into spaces, the *initial topology* on $X$ is the coarsest topology making every $f_i$ continuous ([2.1](#problem-2-1)). Given maps $g_i:Y_i\to X$ from spaces, the *final topology* on $X$ is the finest topology making every $g_i$ continuous: $U\subseteq X$ is open exactly when every $g_i^{-1}(U)$ is open ([2.3](#problem-2-3)). The *product* $\prod_{i\in I}X_i$ of spaces is the set of families $x=(x_i)_{i\in I}$ with $x_i\in X_i$, with projections $\pi_i(x)=x_i$ and the *product topology*, the initial topology for the projections. Its subbasic open sets $\pi_i^{-1}(U)$ are called *cylinders*. The *box topology* on the same set has as basis all products $\prod_iU_i$ with every $U_i$ open. A surjection $q:X\to Y$ between spaces is a *quotient map* if $Y$ carries the final topology for $q$, that is, $V\subseteq Y$ is open exactly when $q^{-1}(V)$ is open. A subset $S\subseteq X$ is *saturated* for $q$ if $S=q^{-1}(q(S))$, that is, if $S$ is a union of fibers of $q$. For an equivalence relation $\sim$ on a space $X$, the *quotient space* $X/{\sim}$ is the set of classes with the final topology for the map $x\mapsto[x]$. For $A\subseteq X$, the space $X/A$ is the quotient by the relation whose classes are $A$ and the singletons outside $A$: it *collapses $A$ to a point*. The *disjoint union* $\bigsqcup_iY_i$ is the set $\bigcup_i\{i\}\times Y_i$ with the final topology for the inclusions $y\mapsto(i,y)$. A map is *open* (or *closed*) if it takes open (or closed) sets to open (or closed) sets. An *embedding* is an injective continuous map that is a homeomorphism onto its image with the subspace topology.

**Worked example: the topology of one coordinate.** Give $\mathbb R^2$ the initial topology for the single map $\pi_1(x,y)=x$ into $\mathbb R$. Its open sets are the sets $U\times\mathbb R$ with $U$ open in $\mathbb R$. The points $(0,0)$ and $(0,1)$ have exactly the same neighborhoods, so the space is not T1. A sequence $(x_n,y_n)$ converges to $(a,b)$ exactly when $x_n\to a$, whatever the $y_n$ do: the sequence $(1/n,n)$ converges to every point of the $y$-axis. Adding $\pi_2$ to the family gives the product topology, which is the Euclidean topology on $\mathbb R^2$ ([2.2](#problem-2-2)(a) and [1.1](#problem-1-1)(c)). The initial topology contains exactly as many open sets as the maps demand, and no more.

<a id="problem-2-1"></a>

**Problem 2.1 [Core: initial topologies] ★★**

Let $X$ be a set and $f_i:X\to Y_i$ ($i\in I$) maps into spaces.

- **(a)** Show that there is a coarsest topology on $X$ making every $f_i$ continuous, the *initial topology*, and that the sets $f_i^{-1}(V)$, with $i\in I$ and $V$ open in $Y_i$, form a subbasis for it ([1.1](#problem-1-1)(b)). Show that it is enough to let $V$ range over a subbasis of each $Y_i$. Test case: describe the open sets of the initial topology on $\mathbb R$ for the single map $x\mapsto x^2$ into $\mathbb R$, and decide whether this topology is Hausdorff.
- **(b)** *(Universal property.)* **Give $X$ the initial topology. Prove that a map $g:Z\to X$ from any space $Z$ is continuous exactly when every composite $f_i\circ g$ is continuous.** For "if", check preimages of subbasic sets ([1.3](#problem-1-3)(a)(iii)). Then show that the property characterizes the initial topology: if a topology $\tau$ on $X$ has it for every $Z$, then $\tau$ is the initial topology. Apply the property to the identity maps between $(X,\tau)$ and $X$ with the initial topology, in both directions.
- **(c)** *(Transitivity.)* Suppose that each $Y_i$ itself carries the initial topology for maps $g_{ij}:Y_i\to Z_{ij}$ ($j\in J_i$). Show that the initial topology on $X$ for the $f_i$ equals the initial topology for all the composites $g_{ij}\circ f_i$. Give two proofs: one with subbases, and one using only the universal property (b).
- **(d)** *(Special cases.)* **Show that the subspace topology on $A\subseteq X$ is the initial topology for the inclusion $A\hookrightarrow X$, and that the product topology on $\prod_iX_i$ is the initial topology for the projections.** Deduce: the restriction of a continuous map to a subspace is continuous; a map $g:Z\to A$ into a subspace is continuous exactly when its composite with the inclusion is; and a map into a product is continuous exactly when its coordinates are. Show that an injective map $f:X\to Y$ is an embedding exactly when $X$ carries the initial topology for $f$.
- **(e)** *(Convergence.)* Show that a sequence $(x_n)$ converges to $x$ in the initial topology exactly when $f_i(x_n)\to f_i(x)$ for every $i$. The key step: a sequence converges to $x$ once it is eventually in every subbasic open set containing $x$. Problem 6.7(a) proves the same statement for nets and filters; that is the second half of export E12. Compare with the worked example above.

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
  Show that $W$ is open and saturated and contains $\mathbb Z\times\mathbb Q$. Show that the image of $W$ contains no basic neighborhood $V\times\bigl((-\delta,\delta)\cap\mathbb Q\bigr)$ of the point $([\mathbb Z],0)$: for a rational $x$ very close to some $c_n$ with $|c_n|<\delta$, the set $W$ allows only a very thin interval around the integer $n$. (Compare *Category Theory Through Problems* 8.8(c), which uses the same set.)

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
- **[3.5](#problem-3-5)**: The tube lemma, compactness of finite products and of $[0,1]$, and Heine–Borel. These are the traditional proofs that Part II revisits (7.5, 7.10, 9.1).
- **[3.6](#problem-3-6)**: Compactness in metric spaces: Lebesgue numbers, uniform continuity, and the equivalence of compactness, sequential compactness, and completeness with total boundedness.
- **[3.7](#problem-3-7)**: The countability axioms, with the Sorgenfrey line as a running counterexample (11.2, 11.3, 12.2).
- **[3.9](#problem-3-9)**: Finite cell complexes as iterated adjunction spaces; Volume II's running examples.
- **Two proofs:** none in this chapter. The proofs in 3.4 and 3.5 are the *traditional* column of Part II's Three proofs problems (7.5, 7.7, 7.9, 7.10, 9.1); come back and compare them there.

**Definitions.** A space is *connected* if it is not the union of two disjoint nonempty open sets; such a pair is a *separation*. A subset is connected if it is connected in the subspace topology, so $\varnothing$ and the singletons are connected. An *interval* is a subset $J\subseteq\mathbb R$ such that $x<z<y$ with $x,y\in J$ implies $z\in J$. A *path* from $x$ to $y$ is a continuous map $\gamma:[0,1]\to X$ with $\gamma(0)=x$ and $\gamma(1)=y$, and $X$ is *path-connected* if any two points are joined by a path. The *components* of $X$ are the classes of the relation "$x$ and $y$ lie in a common connected subset", and the *path components* are the classes of "$x$ and $y$ are joined by a path" ([3.2](#problem-3-2)(a) shows these are equivalence relations). A space is *locally path-connected* if every neighborhood of each point $x$ contains a path-connected open neighborhood of $x$. An *open cover* of $X$ is a family of open sets with union $X$, and a *subcover* is a subfamily that still covers. A space is *compact* if every open cover has a finite subcover; we do not require compact spaces to be Hausdorff. A subset is compact if it is compact in the subspace topology. A space is *sequentially compact* if every sequence has a convergent subsequence. In a metric space, the *diameter* of a nonempty set $S$ is $\operatorname{diam}S=\sup\{d(x,y):x,y\in S\}$; $S$ is *bounded* if its diameter is finite; $X$ is *totally bounded* if for every $\varepsilon>0$ finitely many balls of radius $\varepsilon$ cover $X$; and $d(x,A)=\inf_{a\in A}d(x,a)$ for nonempty $A$. A *Lebesgue number* for an open cover of a metric space is a $\delta>0$ such that every subset of diameter less than $\delta$ lies in some member of the cover. A space is *first countable* if every point has a countable neighborhood base, *second countable* if its topology has a countable basis, *separable* if it has a countable dense subset, and *Lindelöf* if every open cover has a countable subcover. Finally, $S^n=\{x\in\mathbb R^{n+1}:|x|=1\}$ and $D^n=\{x\in\mathbb R^n:|x|\le1\}$, so that $S^{n-1}\subseteq D^n$ is the boundary sphere.

**Worked example: three faces of non-compactness.** The interval $(0,1]$ fails compactness in three ways at once. The open cover $\{(1/n,1]:n\in\mathbb N\}$ has no finite subcover, since a finite subfamily has union $(1/N,1]$. The continuous function $1/x$ is unbounded, so the extreme value theorem ([3.4](#problem-3-4)(d)) fails. The sequence $1/n$ has no subsequence converging in $(0,1]$. In $[0,1]$ all three failures disappear, and the point $0$ is responsible for each repair. Problem [3.6](#problem-3-6) shows that for metric spaces these three faces of compactness are one property, and Part II shows that in general spaces they come apart.

<a id="problem-3-1"></a>

**Problem 3.1 [Core: connectedness] ★**

- **(a)** Show that $X$ is connected exactly when every continuous map $X\to\{0,1\}$, with the discrete topology on $\{0,1\}$, is constant; use this form in the rest of the problem. Show that continuous images of connected sets are connected. Show that if $A$ is connected and $A\subseteq B\subseteq\overline A$, then $B$ is connected; in particular $\overline A$ is connected. Show that a union of connected sets that all contain one point $p$ is connected.
- **(b)** *(Products.)* Show that $X\times Y$ is connected when $X$ and $Y$ are: fix $(a,b)$ and write $X\times Y$ as the union over $x\in X$ of the connected sets $(\{x\}\times Y)\cup(X\times\{b\})$, which all contain $(a,b)$. Deduce the result for finite products. For an arbitrary product of nonempty connected spaces $X_i$, fix a point $a\in\prod_iX_i$ *(Choice: a product of nonempty sets is nonempty)*, and let $D$ be the set of points that differ from $a$ in only finitely many coordinates. Show that $D$ is a union of connected sets containing $a$, each homeomorphic to a finite product, and that $D$ meets every nonempty basic open set ([2.2](#problem-2-2)(a)). Conclude that $\prod_iX_i$ is connected.
- **(c)** Show that every interval in $\mathbb R$ is connected by a supremum argument. Suppose $J=U\cup V$ is a separation with $a\in U$, $b\in V$ and $a<b$, put $s=\sup\{t\in[a,b]:[a,t]\subseteq U\}$, and show that $s$ can lie in neither $U$ nor $V$. Conversely, show that every connected subset of $\mathbb R$ is an interval.
- **(d)** *(Intermediate value theorem.)* Show that if $X$ is connected and $f:X\to\mathbb R$ is continuous, then $f(X)$ is an interval. Deduce that every continuous map $[0,1]\to[0,1]$ has a fixed point.

<a id="problem-3-2"></a>

**Problem 3.2 [Core: components and path components] ★★**

- **(a)** Show that the components of $X$ form a partition of $X$ into connected closed sets, and that every connected subset lies in a single component ([3.1](#problem-3-1)(a)). Show that path-connected spaces are connected. Show that "joined by a path" is an equivalence relation: reverse a path by $t\mapsto\gamma(1-t)$, and concatenate two paths using the pasting lemma ([1.3](#problem-1-3)(c)). Show that each path component lies in a component. Part (b) shows that path components need not be closed.
- **(b)** *(The topologist's sine curve.)* Let $S=\{(x,\sin(1/x)):0<x\le1\}\subseteq\mathbb R^2$. Show that $\overline S=S\cup(\{0\}\times[-1,1])$ and that $\overline S$ is connected. Show that $\overline S$ is not path-connected. Suppose $\gamma=(\gamma_1,\gamma_2)$ is a path in $\overline S$ from $(0,0)$ to $(1,\sin1)$. Let $t_0$ be the largest time with $\gamma_1(t_0)=0$, and use the intermediate value theorem to find times $t_k\downarrow t_0$ with $\gamma_2(t_k)=(-1)^k$, which contradicts continuity of $\gamma_2$ at $t_0$. Deduce that $\overline S$ has one component but two path components, and that the path component $S$ is not closed.
- **(c)** *(Export E13, second half.)* Show that open subsets of a normed space are locally path-connected, because balls are convex. Show that open subsets of locally path-connected spaces are locally path-connected. Then prove: **in a locally path-connected space, the path components are open, and they are exactly the components.** The key steps: a path component is open; its complement is a union of other path components, so it is also closed; and a nonempty open and closed subset of a connected set is the whole set. Deduce that the components of an open subset of $\mathbb R^n$ are open, and that there are at most countably many of them.
- **(d)** *($\pi_0$ as a functor.)* Write $\pi_0(X)$ for the set of path components of $X$. Show that a continuous map $f:X\to Y$ sends each path component into a path component, and so induces a map $\pi_0(f):\pi_0(X)\to\pi_0(Y)$. Check that $\pi_0(1_X)=1_{\pi_0(X)}$ and $\pi_0(g\circ f)=\pi_0(g)\circ\pi_0(f)$, so that $\pi_0$ is a functor from spaces to sets (compare *Category Theory Through Problems* 2.9). Deduce that homeomorphic spaces have path components in bijection. Prove that $\mathbb R\not\cong\mathbb R^2$ and $[0,1)\not\cong(0,1)$: a homeomorphism restricts to a homeomorphism between the complements of a point and its image.

<a id="problem-3-3"></a>

**Problem 3.3 [Application: polygonal paths] ★**

A *segment* in a normed space $V$ is a path $t\mapsto(1-t)p+tq$, and a *polygonal path* is a finite concatenation of segments. A subset is *polygonally path-connected* if any two of its points are joined by a polygonal path inside it.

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

**Bridge: Lebesgue numbers on the interval.** Cover $[0,1]$ by $U_1=[0,\tfrac23)$ and $U_2=(\tfrac13,1]$. A set of diameter less than $\tfrac13$ either misses $[0,\tfrac13]$, and so lies in $U_2$, or meets it, and so lies in $[0,\tfrac23)=U_1$; so $\tfrac13$ is a Lebesgue number. No larger $\delta$ works, because $[\tfrac13,\tfrac23]$ has diameter $\tfrac13$ and lies in neither set. Now compute $f(x)=\max\bigl(d(x,[0,1]\setminus U_1),\,d(x,[0,1]\setminus U_2)\bigr)$: it is positive everywhere, with minimum $f(\tfrac12)=\tfrac16$. If $\operatorname{diam}S<\tfrac16$ and $x\in S$, then $S\subseteq B(x,\tfrac16)$, and this ball lies in whichever $U_i$ is at distance at least $\tfrac16$ from the complement. So the minimum of $f$ is a Lebesgue number, though not the best one. On $(0,1]$, by contrast, the cover $\{(1/n,1]\}$ has no Lebesgue number: the sets $(0,\delta/2)$ are small but lie in no member. Problem 3.6(a) runs the computation with $f$ on any compact metric space.

<a id="problem-3-6"></a>

**Problem 3.6 [Core: compactness in metric spaces] ★★★**

Throughout, $(X,d)$ is a metric space.

- **(a)** *(The Lebesgue number lemma.)* Let $X$ be compact and $\mathcal U$ an open cover. Take a finite subcover $U_1,\dots,U_m$; if some $U_i=X$ there is nothing to prove. Otherwise put $f(x)=\max_id(x,X\setminus U_i)$. Show that $f$ is continuous (each $x\mapsto d(x,A)$ is 1-Lipschitz) and positive, so by [3.4](#problem-3-4)(d) it has a positive minimum $\delta$. Show that $\delta$ is a Lebesgue number for $\mathcal U$. (Compare the prerequisite problem in Section 12B of *Category Theory Through Problems*.)
- **(b)** *(Uniform continuity.)* Let $X$ be compact and $g:X\to Y$ a continuous map into a metric space. Show that $g$ is uniformly continuous: given $\varepsilon>0$, take a Lebesgue number for the cover $\{g^{-1}(B(y,\varepsilon/2)):y\in Y\}$.
- **(c)** *(Compact implies sequentially compact.)* Suppose a sequence $(x_n)$ in a compact $X$ has no convergent subsequence. Show that every point $x$ has a ball containing $x_n$ for only finitely many $n$. If every ball $B(x,1/k)$ contained $x_n$ for infinitely many $n$, choose $n_1<n_2<\cdots$ with $x_{n_k}\in B(x,1/k)$, each time taking the least admissible index. Then cover $X$ by *all* balls that contain $x_n$ for only finitely many $n$, and take a finite subcover. This route uses no choice.
- **(d)** *(Sequentially compact implies complete and totally bounded.)* Show that a Cauchy sequence with a convergent subsequence converges. If $X$ is not totally bounded, fix an $\varepsilon$ for which no finite family of $\varepsilon$-balls covers $X$, and build a sequence whose terms are pairwise at distance at least $\varepsilon$. *(Choice: dependent.)*
- **(e)** *(Back to compactness.)* First show that complete and totally bounded implies sequentially compact. For each $k$ fix a finite cover of $X$ by balls of radius $1/k$ *(Choice: countable)*; pass to nested subsequences, the $k$th lying in one ball of radius $1/k$; and show that the diagonal subsequence is Cauchy. Then show that sequentially compact implies compact. First prove that every open cover has a Lebesgue number: otherwise pick $x_n$ such that $B(x_n,1/n)$ lies in no member *(Choice: countable)*, and examine the limit of a convergent subsequence. Then cover $X$ by finitely many balls of radius $\delta/3$, using total boundedness from (d). Conclude: **for metric spaces, compact $\Leftrightarrow$ sequentially compact $\Leftrightarrow$ complete and totally bounded.**
- **(f)** *(What the metric bought.)* Make a table of the steps in (c)–(e), recording for each step whether it used no choice, countable choice or dependent choice, and where it used the metric: balls of radius $1/k$, a countable neighborhood base, or distances between terms. Problems 7.8 and 9.10 show that in general spaces neither implication holds: $[0,\omega_1)$ is sequentially compact but not compact, and $\beta\mathbb N$ is compact but not sequentially compact. Which of your steps fails in each of those spaces?

<a id="problem-3-7"></a>

**Problem 3.7 [Core: countability axioms] ★★**

- **(a)** Show that a second countable space is first countable, separable and Lindelöf. For separability, choose a point in each nonempty basic set. For the Lindelöf property, for each basic set that lies in some member of the cover, choose one such member. *(Choice: countable, in both.)* Show that metric spaces are first countable.
- **(b)** For metric spaces, show that second countability, separability and the Lindelöf property are equivalent. If $D$ is countable and dense, the balls $B(p,1/n)$ with $p\in D$ form a basis. If $X$ is Lindelöf, cover it by balls of radius $1/n$ for each $n$, take countable subcovers, and collect the centers. *(Choice: countable.)* Deduce that every subspace of $\mathbb R^n$ is second countable.
- **(c)** *(The Sorgenfrey line.)* Show that $\mathbb R_\ell$ ([1.1](#problem-1-1)(c)) is first countable and separable. Show that it is Lindelöf. Given a cover by basic sets $[a,b)$, show that the set $C$ of points not covered by the corresponding open intervals $(a,b)$ is countable: send $x\in C$ to a rational in $(x,b)$ for some $[x,b)$ in the cover containing $x$, and check that distinct points get distinct rationals. Then use that the open set $\bigcup(a,b)$ of $\mathbb R$ is Lindelöf by (b). *(Choice: countable.)* Show that $\mathbb R_\ell$ is not second countable: in any basis, every $x$ is the least element of some basis member contained in $[x,x+1)$, so the map "basis member $\mapsto$ its least element", defined on the members that have one, is onto $\mathbb R$. Conclude from (b) that $\mathbb R_\ell$ is not metrizable. Problems 11.2(d), 11.3 and 12.2 return to $\mathbb R_\ell$: it is normal, but its square is not.

<a id="problem-3-8"></a>

**Problem 3.8 [Application: recognizing quotients by compactness] ★★**

In each part, build a continuous surjection out of a compact space onto a Hausdorff space, check that it identifies exactly the required points, and conclude by [2.3](#problem-2-3)(b) and [3.4](#problem-3-4)(c) that the induced map from the quotient is a homeomorphism.

- **(a)** Let $[0,1]/\{0\sim1\}$ be the quotient identifying $0$ with $1$ and nothing else. Show that $e(t)=(\cos2\pi t,\sin2\pi t)$ induces a homeomorphism $[0,1]/\{0\sim1\}\cong S^1$. Compare [1.3](#problem-1-3)(b).
- **(b)** Show that $D^n/S^{n-1}\cong S^n$, using $x\mapsto\bigl(\sin(\pi|x|)\,x/|x|,\ \cos(\pi|x|)\bigr)$ for $x\ne0$ and $0\mapsto(0,\dots,0,1)$. Check continuity at $0$, and check that the map sends $S^{n-1}$ to the south pole and is injective on the open ball.
- **(c)** Let $T$ be the quotient of the square $[0,1]^2$ by $(0,t)\sim(1,t)$ and $(s,0)\sim(s,1)$. Show that $T\cong S^1\times S^1$, using $(s,t)\mapsto(e(s),e(t))$. Which class contains the four corners?
- **(d)** Let $\mathbb{RP}^n$ be the quotient of $S^n$ by $x\sim-x$, with quotient map $q$. Show that $\mathbb{RP}^n$ is compact. Show that $q$ is open, and that $\mathbb{RP}^n$ is Hausdorff: for $[x]\ne[y]$, take $\varepsilon<\tfrac12\min(|x-y|,|x+y|)$ and compare the images of $B(x,\varepsilon)\cap S^n$ and $B(y,\varepsilon)\cap S^n$. Identifying $S^1$ with the unit complex numbers, show that $z\mapsto z^2$ induces $\mathbb{RP}^1\cong S^1$. (Problem 11.8(b) gives a second proof that $\mathbb{RP}^n$ is Hausdorff.)

<a id="problem-3-9"></a>

**Problem 3.9 [Core: cell complexes] ★★**

Write $\mathring D^n=D^n\setminus S^{n-1}$ for the open ball, $D^0$ for a point, and $S^{-1}=\varnothing$.

- **(a)** *(Attaching cells.)* For a continuous $\varphi:S^{n-1}\to X$, the space $X\cup_\varphi D^n$ ([2.5](#problem-2-5), with $A=S^{n-1}$ closed in $D^n$) is obtained by *attaching an $n$-cell* along $\varphi$. Attaching finitely many $n$-cells at once means forming $X\cup_\varphi\bigl(\bigsqcup_{j=1}^mD^n\bigr)$ along $\varphi:\bigsqcup_{j=1}^mS^{n-1}\to X$. A **finite CW complex** is a space $X$ with subspaces $\varnothing=X^{-1}\subseteq X^0\subseteq X^1\subseteq\cdots\subseteq X^N=X$, where each $X^k$ is obtained from $X^{k-1}$ by attaching finitely many $k$-cells. Show that $X^0$ is a finite discrete space, and that each $X^{k-1}$ is a closed subspace of $X^k$ ([2.5](#problem-2-5)(a)).
- **(b)** Show that every finite CW complex is compact: each $X^k$ is a quotient of $X^{k-1}\sqcup\bigsqcup_jD^k$, a finite disjoint union of compact spaces.
- **(c)** *(Characteristic maps and open cells.)* For each $k$-cell, the composite $\Phi:D^k\to X^{k-1}\sqcup\bigsqcup_jD^k\to X^k\subseteq X$ is its *characteristic map*, and $e=\Phi(\mathring D^k)$ is the *open cell*. Show that $\Phi$ maps $\mathring D^k$ homeomorphically onto $e$, that $e$ is open in $X^k$, and that $X$ is the disjoint union of its open cells as a set. Show that $\Phi(D^k)\subseteq\overline e$ ([1.3](#problem-1-3)(a)(iv)), with equality when $X$ is Hausdorff ([3.4](#problem-3-4)(a)).
- **(d)** *(Cell structures.)* Using (b), [3.4](#problem-3-4)(c) and [3.8](#problem-3-8), exhibit the following.
  - $S^n$ ($n\ge1$) with one $0$-cell and one $n$-cell: show that attaching $D^n$ to a point is the quotient $D^n/S^{n-1}$.
  - $S^1\times S^1$ with one $0$-cell, two $1$-cells $a,b$ and one $2$-cell. In the quotient $T$ of [3.8](#problem-3-8)(c), the image $X^1$ of the boundary of the square is the union of two circles meeting in one point. Show that $T$ is obtained from $X^1$ by attaching the square, which is homeomorphic to $D^2$, along the quotient map restricted to the boundary; the boundary word is $aba^{-1}b^{-1}$.
  - For $g\ge1$, the closed orientable surface $M_g$ of genus $g$, *defined* as the complex with one $0$-cell, $2g$ one-cells $a_1,b_1,\dots,a_g,b_g$ and one $2$-cell attached along the word $a_1b_1a_1^{-1}b_1^{-1}\cdots a_gb_ga_g^{-1}b_g^{-1}$. Write the attaching map explicitly, dividing $S^1$ into $4g$ arcs, and check that $g=1$ recovers the torus.
  - $\mathbb{RP}^n$ with one cell in each dimension $0,\dots,n$. The map $x\mapsto\bigl[x,\sqrt{1-|x|^2}\bigr]$ from $D^n$ to $\mathbb{RP}^n$ restricts on $S^{n-1}$ to the quotient map $S^{n-1}\to\mathbb{RP}^{n-1}$ followed by $[x]\mapsto[x,0]$. Show that it induces a homeomorphism $\mathbb{RP}^{n-1}\cup_qD^n\cong\mathbb{RP}^n$, where $q:S^{n-1}\to\mathbb{RP}^{n-1}$ is the quotient map. The key step is that every line through $0$ in $\mathbb R^{n+1}$ meets the closed upper hemisphere in exactly one point, unless it lies in the equator. Then induct on $n$, starting from the point $\mathbb{RP}^0$.
- **(e)** *(Hausdorff: a forward reference.)* A quotient of a compact Hausdorff space need not be Hausdorff: show that in $[0,1]/(0,1)$ the points $[0]$ and $[(0,1)]$ cannot be separated. Explain why each complex in (d) is nevertheless Hausdorff. Problem 11.8(b) proves, using normality, that every finite CW complex is Hausdorff.

<a id="exit-3"></a>

**Exit 3 [What sequences proved] ★★**

- **(a)** List the results of Chapters 1–3 whose proofs used sequences, for example [1.4](#problem-1-4)(b), [1.6](#problem-1-6)(a), [3.2](#problem-3-2)(b) and [3.6](#problem-3-6)(c)–(e). For each, decide whether the proof needed a metric, or only a countable neighborhood base at each point.
- **(b)** In a metric space, show that $x\in\overline A$ exactly when some sequence in $A$ converges to $x$. Locate the step that uses the neighborhood base $\{B(x,1/n)\}$, and the choice it makes. Problem 4.5 isolates exactly this hypothesis.
- **(c)** Give $\mathbb R$ the *cocountable topology*, whose open sets are $\varnothing$ and the complements of countable sets. Show that a sequence converges only if it is eventually constant, yet $2\in\overline{(0,1)}$. Conclude that no sequence detects this closure point, and that the identity map from this space to $\mathbb R$ with the discrete topology preserves limits of sequences without being continuous. Part II asks what replaces sequences when there is no countable neighborhood base.
