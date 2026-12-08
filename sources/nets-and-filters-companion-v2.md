---
title: 'Nets and Filters: Companion'
subtitle: 'Hints first, then complete solutions'
---

Problem numbers refer to [the workbook](nets-and-filters.md). Try each problem before reading its hint. The solutions in the second half are terse: they give every idea and every construction, but leave routine verifications to you.

# Hints

## Part 0

**0.1.** Preimages commute with unions and intersections, so it is enough to check cylinders.

**0.2.** (a) Add the open complement to a cover. (b) Separate a point outside $K$ from each point of $K$, then take a finite subcover. (c) Pull the cover back. (d) Apply the idea of (b) to the compact set $K\setminus V$.

**0.3.** Enumerate each set and map $\mathbb N\times\mathbb N$ onto the union.

**0.4.** Order the linearly independent subsets by inclusion. A finite subset of a union of a chain lies in a single member.

**0.5.** (b) If some initial segment of $W$ is uncountable, cut $W$ at the least such point. (c) Use 0.3 on the initial segments determined by the elements of a countable set.

**0.6.** (b) The set $(a,c]$ is $(a,c^+)$, where $c^+$ is the successor of $c$, unless $c$ is greatest.

## Part 1

**1.1.** A basic neighborhood of $\mathbf 1$ tests only finitely many coordinates. A sequence of finite-support points involves only countably many coordinates in total.

**1.2.** At an upper bound, use the intersection of the two neighborhoods. For the converse, every neighborhood contains some term.

**1.3.** For the reverse direction, start with an open set whose inverse image is not open and use 1.2 on the complement of that inverse image.

**1.4.** (a) Coordinates of a convergent sequence are eventually constant. (b) If a sequence visits $S$ infinitely often, extract a subsequence there. (c) One topology is finer, and sequentially open sets are defined by sequences.

**1.5.** (a) Intersect the first $n$ members. (b), (c) Pick one point from each member of a decreasing base.

**1.6.** (b) A countable subset of $[0,\omega_1)$ has a strict upper bound (0.5).

**1.7.** (a) The net is increasing. (b) Compare $s_{F_0}$ with $s_{F_0\cup\{i\}}$. (c) Bound the sums over finite sets disjoint from a fixed $F_0$. (d) Use (c).

## Part 2

**2.1.** To show closure under intersection, find one base member inside both witnesses.

**2.2.** Compare the actual sets of tail values rather than their positions.

**2.3.** Test the singleton $\{0\}$.

**2.4.** The index $(B,c)$ lies above $(B,b)$ for every $c\in B$.

**2.5.** (c) If all nets formed a set, consider the union of all their index sets.

## Part 3

**3.1.** The neighborhood filter itself converges; use it to show that no smaller filter does.

**3.2.** Inverse images commute with intersections. For the converse, if $f_*\mathcal N(p)\to f(p)$, pull back each open neighborhood of $f(p)$.

**3.3.** (c) Pushforward is monotone: $\mathcal G\subseteq\mathcal G'$ implies $f_*\mathcal G\subseteq f_*\mathcal G'$. Try $g$ constant. (d) If $g_*\mathcal F\not\to L$, pick points from a decreasing base that avoid a fixed preimage. (e) Use $\mathcal F=\mathcal N^*_E(a)$.

**3.4.** Use the sets $A\cap U$ and ask whether any can be empty.

**3.5.** (a) A filter cannot contain disjoint sets. When separation fails, use the intersections of one neighborhood from each point. (c) What is $\mathcal N(p)$ in the cofinite topology?

**3.6.** A basic neighborhood of $p$ is an intersection of finitely many cylinders. In the box topology, look at the singleton $\{\mathbf 1\}$.

**3.7.** (a) Finite intersections of sets $f_i^{-1}(V)$ form a neighborhood base. (b) To show $g$ preserves limits, push forward along each $f_i$. (d) For nets, apply (a) to the tail filter of $(g(z_e))$, or argue directly with 1.3 and 3.6.

## Part 4

**4.1.** Compare the tails themselves with their supersets. For the refinement, intersect one set from each filter.

**4.2.** A new index can record a *request* $(d,U)$ together with a *witness* $e$. Only the requests need to grow stricter.

**4.3.** (a) $T_d$ belongs to $\mathcal T\subseteq\mathcal G$. (b) This is 4.2 with neighborhoods replaced by members of $\mathcal G$. (f) Repeat terms.

**4.4.** Convert an empty total intersection into an open cover. For a filter, work with the closures of its members.

**4.5.** (a) The first coordinate stays convergent on any subnet. (b) Show that $V$ meets $\pi_K\big(C\cap(U\times K)\big)$. (c) Cover $\{x\}\times K$ by basic boxes inside $W$, then use compactness of $K$.

**4.6.** (b) The closure of $\Delta$ contains $\Delta$, which projects onto $K$. Then unwind what it means for $(\infty,k)$ to be in $\overline\Delta$.

**4.7.** (a) Surjectivity makes the preimages nonempty. (b) Pick $x_e$ with $f(x_e)=y_e$.

**4.8.** (a) Repeatedly take the least value among the remaining terms. (d) Consider the least $\alpha$ for which $[0,\alpha]$ is not covered by finitely many members. (e) If $a<c$, some member of $\mathcal F$ misses $[0,a]$.

**4.9.** (a) A limit of a net in a closed set stays in the set. (b) A net in $K$ converging to $p$ has a subnet converging in $K$. (c) For a net in $C$ whose image tends to $y$, index by pairs $(V,c)$ with $f(c)\in V$.

**4.10.** (a) Show that the supremum is attained and cannot be less than $1$. (b) If $x>c$, then $[0,x]$ meets every member. (c) Tails shrink, so $\sup T_d$ decreases as $d$ increases.

## Part 5

**5.1.** Try the base $C\cap B$ for $C\in\mathcal U$. For a finite set, consider the complements of its singletons.

**5.2.** Pull back complementary subsets. For cluster points, a neighborhood missing from $\mathcal U$ would have its complement in $\mathcal U$.

**5.3.** The upper bound of a nonempty chain is its union. Two sets in the union lie in a common chain member.

**5.4.** (a) If some $C\in\mathcal F$ missed $X\setminus B$, then $C\subseteq B$. (c) Use a neighborhood not in $\mathcal F$.

**5.5.** Every ultrafilter clusters on a compact space. In the other direction, the convergent ultrafilter is the refinement from 4.1.

**5.6.** (a) Extend the tail filter to an ultrafilter, then realize it as a subnet. (c) What would you apply Zorn's lemma to?

**5.7.** Disjoint sets cannot both be in an ultrafilter, and a union is in an ultrafilter if one of its pieces is.

**5.8.** (a) Push forward to a compact interval. (c) Intersect two members of $\mathcal U$. (e) Combine the sets $\{n:|x_n-c|<\varepsilon\}$ with the cofinite filter.

## Part 6

**6.1.** (a) Cover each slice $\{x\}\times K$ by finitely many open sets, then apply the tube lemma. (c) What would the inductive step look like at an infinite stage?

**6.2.** (a) If $M$ is a maximal cover with no finite subcover and $U\notin M$ is open, then $M\cup\{U\}$ has a finite subcover. (b) If no coordinate's cylinders cover, pick an uncovered point in each coordinate.

**6.3.** Fix the product ultrafilter before selecting any coordinate limits.

**6.4.** (a) Push the tail filter of a universal subnet to each coordinate. (b) Line the proofs up step by step: maximal object, then coordinates, then finiteness.

**6.5.** A space with finitely many open sets is compact. Finitely many choices need no axiom.

**6.6.** The hat of a singleton contains only one ultrafilter. Every nonempty hat contains a principal ultrafilter.

**6.7.** Use all of the identities from 6.6. Then test convergence only on the hats containing $\mathcal U$.

**6.8.** (b) Each condition involves at most three coordinates.

**6.9.** If a convergent filter contains $O$, its limit lies in $\overline O$. Arrange $\overline O\subseteq V$ before taking the hat of $f^{-1}(O)$. (e) The principal ultrafilters are dense, so use 1.2.

**6.10.** (a) Let $A$ be the set of indices in the even-numbered positions of the subsequence and consider the clopen set $\widehat A$. (b) What does a neighborhood $\{e_m\}$ force on a subnet?

**6.11.** (b) A continuous real function on a compact space is bounded. Use uniqueness in 6.9.

## Part 7

**7.1.** (c) Combine a set of small diameter with a point of it near $p$.

**7.2.** Pick a point from the intersection of the first $n$ small sets.

**7.3.** (b) Use uniform continuity and compare every refinement with one fixed fine partition.

**7.4.** (c) Use 3.1: a topology is determined by its neighborhood filters.

**7.5.** (b) Each generation of intervals covers $[0,1]$. Pick a further subsequence with summable lengths.

## Epilogue

**E.1.** The completed table is below; compare it with yours.

**E.2.** Go row by row and keep the five columns honest: "used compactness" is not the same as "used a subnet".

**E.3.** Ask in each case what the indices were *for*, and what the finite subcover was *for*.

# Solutions

## Part 0

### 0.1. The product topology

(a) A topology containing the cylinders contains their finite intersections and all unions of those. These finite intersections are the stated products, they cover $X$, and the intersection of two of them is again one. So their unions form a topology, which is therefore the product topology. (b) $\pi_i^{-1}(U)$ is a cylinder. (c) Compositions of continuous maps are continuous. Conversely, $g^{-1}(\pi_i^{-1}(U))=(\pi_i\circ g)^{-1}(U)$ is open, and preimages commute with finite intersections and unions, so $g^{-1}$ of every basic open, and hence of every open, is open.

### 0.2. Compactness basics

(a) Let $F\subseteq K$ be closed. Write each set of a relatively open cover of $F$ as $F\cap W$ with $W$ open in $K$. Add $K\setminus F$ to cover $K$, take a finite subcover, and discard $K\setminus F$.

(b) Let $p\notin K$. For each $z\in K$, choose disjoint opens $U_z\ni z$ and $V_z\ni p$. Finitely many $U_z$ cover $K$, and the intersection of the matching $V_z$ is an open neighborhood of $p$ missing $K$.

(c) Preimages of an open cover of $f(X)$ cover $X$; a finite subcover maps onto a finite subcover.

(d) If $V=K$, take $O=K$. Otherwise $K\setminus V$ is compact by (a). Separate $y$ from each of its points and take finitely many neighborhoods $W_1,\dots,W_n$ covering $K\setminus V$, with matching neighborhoods $O_1,\dots,O_n$ of $y$. Put $O=\bigcap O_j$ and $W=\bigcup W_j$. Then $O\subseteq K\setminus W$, which is closed and contained in $V$, so $\overline O\subseteq V$.

### 0.3. Countable unions

Discard empty sets. Choose a surjection $\mathbb N\to A_n$ for each $n$; this is a countable family of choices. Together they give a surjection $\mathbb N\times\mathbb N\to\bigcup A_n$, and $\mathbb N\times\mathbb N$ is countable via $(n,m)\mapsto2^n3^m$.

### 0.4. A first use of Zorn's lemma

The linearly independent subsets, ordered by inclusion, form a nonempty poset, since $\varnothing$ is one. The empty chain is bounded by $\varnothing$. The union of a nonempty chain is independent, since any finite subset of it lies in one member. Zorn gives a maximal independent set $M$. If some $v\notin\operatorname{span}M$, then $M\cup\{v\}$ is independent, contradicting maximality.

### 0.5. The first uncountable ordinal

(a) The successor of $x$ is the least element of $\{y:y>x\}$. The set of values of a strictly decreasing sequence would have no least element.

(b) If every proper initial segment of $W$ is countable, let $\Omega=W$. Otherwise let $w_0$ be the least $w$ with $\{x<w\}$ uncountable, and let $\Omega=\{x\in W:x<w_0\}$. Its proper initial segments are $\{x<w\}$ with $w<w_0$, which are countable by minimality.

(c) If $m$ were greatest, then $\Omega=\{x<m\}\cup\{m\}$ would be countable. For countable $C\subseteq\Omega$, the set $\bigcup_{c\in C}\{x\le c\}$ is countable by 0.3, so some $x$ lies outside it, and that $x$ exceeds every $c$. The supremum is the least element of the nonempty set of upper bounds.

### 0.6. Order topologies

(a) The family contains $L$, so it covers. The intersection of two of these intervals is an interval of one of the listed forms, or empty. For Hausdorff, let $x<y$. If some $z$ lies strictly between them, use $[0,z)$ and $(z,\to)$. Otherwise use $[0,y)$ and $(x,\to)$, which are disjoint.

(b) $(a,c]$ equals $(a,c^+)$, or $(a,\to)$ if $c$ is greatest. Likewise $\{0\}=[0,0^+)$, or $L$ if $L=\{0\}$. A basic open containing $c>0$ is of the form $(a,b)$, $(a,\to)$, $[0,b)$ or $L$; it contains $(a,c]$ in the first two cases and $(0,c]$ in the others.

## Part 1

### 1.1. Where sequences fail

(a) A basic neighborhood of $\mathbf 1$ requires the value $1$ on a finite set $F$, and $\mathbf 1_F\in A$ passes that test.

(b) The union of the supports of a sequence in $A$ is countable (0.3), so it misses some coordinate $i$. The open set $\{x:x_i=1\}$ contains $\mathbf 1$ and no term of the sequence.

(c) A neighborhood testing $F$ contains every $x_G$ with $G\supseteq F$.

### 1.2. Nets detect closure

If a net in $A$ converges to $p$, every neighborhood of $p$ contains a term, so it meets $A$. Conversely, preorder the pairs by $(U,a)\le(V,b)$ when $V\subseteq U$. For two pairs, $U\cap V$ is an open neighborhood of $p$ and meets $A$, so a pair with first component $U\cap V$ is an upper bound. The net $(U,a)\mapsto a$ is eventually in each open neighborhood $W$: start from any pair with first component $W$. Using all pairs avoids choosing a representative from each of a whole family of nonempty sets at once.

### 1.3. Nets detect continuity

If $f$ is continuous, the preimage of an open neighborhood of $f(p)$ is an open neighborhood of $p$, and a net tending to $p$ is eventually in it. Conversely, let $V$ be open with $f^{-1}(V)$ not open. Pick $p\in f^{-1}(V)$ with no open neighborhood inside $f^{-1}(V)$. Then $p\in\overline{X\setminus f^{-1}(V)}$, and 1.2 gives a net in that complement tending to $p$. Its image avoids $V$, so it does not tend to $f(p)$.

### 1.4. A sequence test gives the wrong answer

(a) Each coordinate projection is continuous into a discrete space, so the coordinates of a convergent sequence are eventually constant, equal to those of the limit. Hence the limit vanishes outside the countable union of the supports. But $S\supseteq A$, so $\mathbf 1\in\overline S\setminus S$ by 1.1.

(b) $\varnothing$ and $X$ are sequentially open. For a union, a sequence tending to a point of the union is eventually in a member containing that point. For a finite intersection, take the largest of the finitely many thresholds. If a sequence tends to $x\notin S$ but visits $S$ infinitely often, the corresponding subsequence lies in $S$ and tends to $x$, contradicting (a). So $X\setminus S$ is sequentially open.

(c) Every originally open set is sequentially open, so the new topology is finer; hence its convergent sequences also converge originally. Conversely, if $x_n\to x$ originally, then $(x_n)$ is eventually in every sequentially open $U\ni x$, by definition. So the convergent sequences and their limits agree. The topologies differ because $X\setminus S$ is open in one but not in the other.

### 1.5. Where sequences suffice

(a) Replace $V_n$ by $V_1\cap\dots\cap V_n$.

(b) If $p\in\overline A$, choose $a_n\in A\cap U_n$ (a countable choice). Any neighborhood contains some $U_N$, which contains $U_n$ for $n\ge N$, so $a_n\to p$. The converse holds for any net.

(c) The forward direction is as in 1.3. If $f$ is not continuous at $p$, there is a neighborhood $W$ of $f(p)$ such that no $U_n$ lies inside $f^{-1}(W)$. Choose $x_n\in U_n\setminus f^{-1}(W)$. Then $x_n\to p$ but $f(x_n)\notin W$ for every $n$.

(d) Use the balls $B(p,1/n)$.

(e) By 1.1 the point $\mathbf 1$ is in $\overline A$ but is the limit of no sequence from $A$. By (b), it therefore has no countable neighborhood base.

### 1.6. A point at the end of a long line

(a) The sets $(\alpha,\omega_1]$ with $\alpha<\omega_1$ form a neighborhood base at $\omega_1$ (0.6), and each contains the successor of $\alpha$, which lies in $[0,\omega_1)$.

(b) The terms of a sequence in $[0,\omega_1)$ have a strict upper bound $\beta<\omega_1$ by 0.5(c), so the neighborhood $(\beta,\omega_1]$ contains no term. By 1.5(b), $\omega_1$ has no countable neighborhood base.

(c) The index set is totally ordered, hence directed, and every $\gamma>\alpha$ lies in $(\alpha,\omega_1]$.

### 1.7. Nets in analysis: unordered sums

(a) $F\subseteq G$ implies $s_F\le s_G$. If $S=\sup s_F<\infty$, pick $F_0$ with $s_{F_0}>S-\varepsilon$; then $S-\varepsilon<s_F\le S$ for all $F\supseteq F_0$. Conversely, if the net converges to $s$, then $s_F<s+1$ for $F\supseteq F_0$, and every $s_G\le s_{G\cup F_0}<s+1$.

(b) Choose $F_0$ with $|s_F-s|<\varepsilon/2$ for all $F\supseteq F_0$. For $i\notin F_0$, $|a_i|=|s_{F_0\cup\{i\}}-s_{F_0}|<\varepsilon$. So $\{i:|a_i|\ge\varepsilon\}\subseteq F_0$. The nonzero indices form the union over $n$ of the finite sets $\{i:|a_i|\ge1/n\}$.

(c) If the family is summable, choose $F_0$ with $|s_F-s|<1$ for $F\supseteq F_0$. For finite $G$ disjoint from $F_0$, $|s_G|=|s_{F_0\cup G}-s_{F_0}|<2$. Applying this to the positive terms of $G$ and to the negative terms separately gives $\sum_G|a_i|<4$. So $\sum_F|a_i|\le\sum_{F_0}|a_i|+4$ for every finite $F$, and (a) applies. Conversely, let $P=\sum a_i^+$ and $N=\sum a_i^-$, both finite by (a). Choose $F_0$ with partial sums of $a^+$ and $a^-$ over $F_0$ within $\varepsilon$ of $P$ and $N$. Every $F\supseteq F_0$ then has $|s_F-(P-N)|<2\varepsilon$.

(d) $\sum1/n=\infty$, so (c) applies.

(e) Given $\varepsilon$ and $F_0$, every $n\ge\max F_0$ has $\{1,\dots,n\}\supseteq F_0$. So the partial sums are eventually within $\varepsilon$ of $s$.

## Part 2

### 2.1. Bases and tails

(a) The supersets of base members include $X$, exclude $\varnothing$, and are upward closed. If $A_1\supseteq B_1$ and $A_2\supseteq B_2$ with $B_1,B_2$ in the base, some base member lies in $B_1\cap B_2\subseteq A_1\cap A_2$. Any filter containing the base contains all these supersets.

(b) Each tail contains its starting value. If $e$ is above $d_1$ and $d_2$, then $T_e\subseteq T_{d_1}\cap T_{d_2}$. A set contains a tail exactly when the net is eventually in it.

### 2.2. Same filter, different nets

(a) Every tail of either sequence equals $\{1/n,1/(n+1),\ldots\}$ for some $n$, and every such set occurs as a tail of both.

(b) $(0,1)$ contains all terms from the second one on, so it belongs. $E$ and $\mathbb R\setminus E$ each omit infinitely many terms, so neither belongs.

### 2.3. Same limits, different filters

For $p\ne0$, disjoint intervals around $p$ and $0$ show that neither sequence is eventually near $p$. The set $\{0\}$ is in the tail filter of the constant sequence but not of $(1/n)$. Equal tail filters force equal limits, since a limit is a statement about eventual membership in neighborhoods. The converse fails here.

### 2.4. Every filter is exactly a tail filter

(a) The index set is nonempty because $X\in\mathcal F$ and $X\ne\varnothing$. Given $(B,b)$ and $(C,c)$, the set $B\cap C$ is in $\mathcal F$ and nonempty; pair it with any of its points to get an upper bound. The preorder is not antisymmetric in general: $(B,b)\le(B,c)\le(B,b)$ for $b\ne c$.

(b) Every value on the tail at $(B,b)$ lies in $B$, and each $c\in B$ is the value at $(B,c)\ge(B,b)$. So the tail is exactly $B$.

(c) By (b) the tails are precisely the members of $\mathcal F$, and their supersets form $\mathcal F$.

(d) Every tail filter is a filter (2.1), and (c) realizes every filter. Different nets can give the same filter (2.2).

### 2.5. A set's worth of nets

(a) The index set of 2.4 is a subset of $\mathcal P(X)\times X$.

(b) By (a) every class has a member indexed inside $\mathcal P(X)\times X$, and classes are determined by their tail filters, which are exactly the filters on $X$ (2.4).

(c) The preorder on $S$ is directed, and the constant net at a point of $X$ is a net indexed by $S$. If all nets in $X$ formed a set, the union $Z$ of their index sets would be a set. Taking $S=\{T\}$ for an arbitrary set $T$ would give $T\in Z$ for every set $T$, so $Z$ would be a set of all sets, which is impossible.

## Part 3

### 3.1. Recover the topology

(a) The intersection of two neighborhoods contains the intersection of their open witnesses. The other filter axioms are immediate. Convergence to $p$ means containing $\mathcal N(p)$ by definition.

(b) The tail filter records exactly the sets the net is eventually in.

(c) If $U\in\mathcal N(p)$ for each $p\in U$, then $U$ is the union of the open sets it contains around its points. The converse is immediate.

(d) The convergence relation gives each $\mathcal N(p)$ as the least filter converging to $p$, and then (c) gives the open sets. For nets, 2.4 provides a net for every filter and (b) transfers its limits. Sequences cannot do this, by 1.4(c).

### 3.2. Pushforward and continuity

(a) Preimages preserve $X$, $\varnothing$, inclusions and finite intersections, and $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$. The net $(f(x_d))$ is eventually in $B$ exactly when $(x_d)$ is eventually in $f^{-1}(B)$.

(b) If $f$ is continuous and $\mathcal F\to p$, the preimage of each open neighborhood of $f(p)$ is in $\mathcal F$, so $f_*\mathcal F\to f(p)$. Conversely, apply the hypothesis to $\mathcal N(p)\to p$. For open $V$ and $p\in f^{-1}(V)$, this gives $f^{-1}(V)\in\mathcal N(p)$, so $f^{-1}(V)$ is open by 3.1(c).

### 3.3. Limits in analysis are filter limits

(a) $E$ is a member (take $U=X$). Intersections are handled by $U\cap V$. The hypothesis says exactly that every $(U\cap E)\setminus\{a\}$ is nonempty; without it some member is empty. For instance, if $a$ is isolated in $E\cup\{a\}$, the filter is improper.

(b) $f_*\mathcal N^*_E(a)\to L$ says that for each $\varepsilon$, $f^{-1}(L-\varepsilon,L+\varepsilon)$ contains $(a-\delta,a+\delta)\cap E\setminus\{a\}$ for some $\delta$: this is the $\varepsilon$–$\delta$ definition. Replace $E$ by $E\cap(a,\infty)$ for right-hand limits. For $x\to+\infty$, the neighborhoods of $+\infty$ in $[-\infty,+\infty]$ contain sets $(M,+\infty]$. For $E=\mathbb N$ and $a=+\infty$, the members are the sets containing all $n>M$: this is the cofinite (Fréchet) filter, and its pushforward along $n\mapsto x_n$ is the tail filter of $(x_n)$.

(c) Since $(f\circ g)_*=f_*g_*$ and pushforward is monotone, the condition gives $(f\circ g)_*\mathcal N^*(a)\supseteq f_*\mathcal N^*(b)\supseteq\mathcal N(L)$. Concretely, the condition says that $g(x)\to b$ and that $g(x)\ne b$ for all $x\ne a$ near $a$. For a counterexample take $g\equiv b$ and $f=\mathbf 1_{\{b\}}$: then $\lim_{y\to b}f(y)=0$ but $f\circ g\equiv1$.

(d) Let $B_1\supseteq B_2\supseteq\cdots$ be a base of $\mathcal F$ (as in 1.5(a)). If the tail filter $\mathcal T$ of $(x_n)$ refines $\mathcal F$, then $g_*\mathcal T\supseteq g_*\mathcal F$, so convergence passes to $g(x_n)$. If $g_*\mathcal F\not\to L$, some neighborhood $W$ of $L$ has $g^{-1}(W)\notin\mathcal F$. Choose $x_n\in B_n\setminus g^{-1}(W)$. Then $(x_n)$ refines $\mathcal F$, but $g(x_n)\notin W$ for every $n$.

(e) The sets $(U_n\cap E)\setminus\{a\}$, for a decreasing neighborhood base $(U_n)$, form a countable base of $\mathcal N^*_E(a)$. A sequence refines this filter exactly when it tends to $a$ and is eventually in $E\setminus\{a\}$. Changing finitely many terms does not change the tail filter, so these are, up to such changes, the sequences of Heine's criterion. Apply (d) with $g=f$.

### 3.4. Closure

If $p\in\overline A$, the sets $A\cap U$ with $U\in\mathcal N(p)$ are nonempty and closed under binary intersection, so they form a base. The filter they generate contains $A$ and all of $\mathcal N(p)$. Conversely, such a filter contains every $A\cap U$, and properness makes these nonempty.

### 3.5. Uniqueness and separation

(a) In a Hausdorff space, convergence to two points would put two disjoint sets in one filter. If distinct $p,q$ cannot be separated, the sets $U\cap V$ with $U\in\mathcal N(p)$ and $V\in\mathcal N(q)$ are nonempty and closed under binary intersection. The filter they generate converges to both $p$ and $q$. By 2.4 and 3.1(b): $X$ is Hausdorff exactly when every net has at most one limit.

(b) $\mathcal N(p)=\{X\}$, so every filter converges to every point.

(c) $X\setminus\{p\}$ is open, so points are closed. $\mathcal N(p)$ consists of the cofinite sets containing $p$. An injective sequence is eventually outside any finite set, so its tail filter contains every cofinite set, and therefore every $\mathcal N(p)$.

### 3.6. Product convergence

The forward direction follows from 3.2, since projections are continuous. Conversely, each cylinder of an open neighborhood of $p_i$ lies in $\mathcal F$, hence so does each finite intersection of cylinders, and these form a neighborhood base at $p$. The net version follows from 3.2(a). The finiteness matters because filters are closed only under *finite* intersections. In the box topology on $\{0,1\}^{\mathbb N}$, the singleton $\{\mathbf 1\}$ is open. The sequence $\mathbf 1_{\{1,\dots,n\}}$ converges coordinatewise to $\mathbf 1$ but never enters $\{\mathbf 1\}$.

### 3.7. Initial topologies

(a) Each $f_i$ is continuous, so 3.2 gives the forward direction. Conversely, the hypothesis puts every $f_i^{-1}(V)$, with $V$ an open neighborhood of $f_i(p)$, into $\mathcal F$. Their finite intersections form a neighborhood base at $p$.

(b) If $\mathcal H\to z$ in $Z$, then $(f_i)_*g_*\mathcal H=(f_i\circ g)_*\mathcal H\to f_i(g(z))$ for all $i$, so $g_*\mathcal H\to g(z)$ by (a). Now apply 3.2. The other direction is composition.

(c) A subspace has the initial topology for the inclusion map, and a product has the initial topology for the projections, so 3.6 and 0.1(c) are special cases.

(d) Let $z_e\to z$ in $Z$. A basic neighborhood of $g(z)$ is $\bigcap_{j=1}^nf_{i_j}^{-1}(V_j)$. Each $f_{i_j}\circ g$ is continuous, so $f_{i_j}(g(z_e))$ is eventually in $V_j$ (1.3). Take a common upper bound of the $n$ thresholds; beyond it, $g(z_e)$ is in the basic neighborhood. Now 1.3 gives continuity. Comparison: 0.1(c) is the shortest, since preimages commute with the operations that generate the topology. The filter proof says most clearly *why* the theorem holds: convergence in an initial topology is tested map by map. The net proof is the filter proof plus bookkeeping of thresholds.

## Part 4

### 4.1. Clustering is possible refinement

(a) Every tail is in the tail filter, and every member contains a tail.

(b) A neighborhood of $p$ meets $B$ for every neighborhood exactly when $p\in\overline B$.

(c) If $p$ clusters, the sets $B\cap U$ with $B\in\mathcal F$ and $U\in\mathcal N(p)$ are nonempty and closed under binary intersection. The filter they generate contains $\mathcal F$ and $\mathcal N(p)$. Conversely, a refinement converging to $p$ contains each $B\cap U$, so none is empty.

### 4.2. From frequent visits to a convergent subnet

(a) If the net is eventually in $B$ beyond $d$, the subnet is eventually in $B$, since eventually $\phi(e)\ge d$. A limit of a refinement is a cluster point by 4.1.

(b) The triple set is nonempty. Two triples have an upper bound: take an upper bound $d''$ of the first entries, intersect the neighborhoods, and use clustering to find a witness $e\ge d''$. Given $d_0$, start at a triple with $d=d_0$: every later witness satisfies $e\ge d\ge d_0$. Given a neighborhood $U_0$, start at a triple with $U=U_0$: every later witness has $x_e\in U_0$. The preorder ignores witnesses, so $\phi$ need not preserve order.

### 4.3. Subnets are refinements

(a) $T_d\in\mathcal T\subseteq\mathcal G$, so $B\cap T_d\neq\varnothing$.

(b) The index set is nonempty, using $(X,d,d)$. For an upper bound of two triples, take $B\cap B'$, an upper bound $d''$ of the second entries, and a witness from (a). Given $d_0$, every triple above $(X,d_0,d_0)$ has $e\ge d_0$. The tail at $(B,d,e)$ consists of the values $x_{e'}$ with $x_{e'}\in B'\subseteq B$ and $e'\ge d'\ge d$, so it lies in $B\cap T_d$. Conversely, each $x_{e'}\in B\cap T_d$ with $e'\ge d$ is the value at $(B,d,e')\ge(B,d,e)$.

(c) The sets $B\cap T_d$ lie in $\mathcal G$, and each $B\in\mathcal G$ contains one of them, so the subnet's tail filter is $\mathcal G$. Combined with 4.2(a), this proves the claim.

(d) If $p$ clusters, 4.1 gives a refinement $\mathcal G\to p$, and (c) gives a subnet with tail filter $\mathcal G$, which converges to $p$ by 3.1.

(e) For an order-preserving $\phi$ with cofinal image: given $d$, pick $e_0$ with $\phi(e_0)\ge d$; then $e\ge e_0$ implies $\phi(e)\ge\phi(e_0)\ge d$. The second inclusion is 4.2(a). By (c), every Aarnes–Andenæs subnet has the same tail filter as some Kelley subnet. So the three notions agree up to tail filters, and that is all that topology sees.

(f) $\phi(n)=\lceil n/2\rceil$ gives $x_1,x_1,x_2,x_2,\ldots$, which is a subnet but not a subsequence.

### 4.4. Four faces of compactness

(i)⇔(ii): The complements of a family of closed sets cover $X$ exactly when the total intersection is empty, and a finite subcover corresponds to an empty finite intersection.

The finite intersections of a FIP family are nonempty and closed under binary intersection, so they form a base.

(ii)⇒(iii): The closures of the members of a filter have FIP, since finitely many of them contain the nonempty intersection of the corresponding members. Their total intersection consists of cluster points by 4.1(b).

(iii)⇒(ii): A closed FIP family generates a filter. A cluster point of that filter lies in the closure of every member, so in every member of the family.

(iii)⇒(iv): Apply 4.2 to the tail filter.

(iv)⇒(iii): Represent the filter by a net (2.4), take a convergent subnet, and use 4.2(a) and 4.1(a).

### 4.5. Closed projections, three ways

(a) Preorder the pairs by reverse inclusion of $U$, as in 1.2, and use $c$ as the value. The first coordinates tend to $p$. By 4.4, the second coordinates have a subnet tending to some $k$. Applying the same index map to the pairs, the first coordinates still tend to $p$ (4.2(a)). By 3.6 the pairs tend to $(p,k)$, which lies in $\overline C=C$ by 1.2.

(b) Each $C\cap(U\times K)$ is nonempty because $U$ meets $\pi_X(C)$, and these sets are closed under binary intersection. Their images under $\pi_K$ form a base of the pushforward to $K$, which has a cluster point $k$ by 4.4. For neighborhoods $U$ of $p$ and $V$ of $k$, the set $V$ meets $\pi_K(C\cap(U\times K))$, so $C$ meets $U\times V$. Hence $(p,k)\in\overline C=C$.

(c) For each $k\in K$, choose a basic box $U_k\times V_k\subseteq W$ containing $(x,k)$. Finitely many $V_{k_1},\dots,V_{k_n}$ cover $K$. Put $U=\bigcap_jU_{k_j}$; then $U\times K\subseteq\bigcup_jU_{k_j}\times V_{k_j}\subseteq W$. Now if $x\notin\pi_X(C)$, then $\{x\}\times K$ lies in the open set $W=(X\times K)\setminus C$, and the tube $U\times K$ misses $C$, so $U$ misses $\pi_X(C)$.

(d) Only the net proof needed a subnet and product convergence; it is the longest. Compactness enters through a finite subcover in (c), a convergent subnet in (a), and a cluster point in (b). Proofs (b) and (c) are equally short and are dual to each other: (c) shows the complement of $\pi_X(C)$ is open, while (b) shows a closure point of $\pi_X(C)$ lies in it.

### 4.6. The converse: closed projections force compactness

(a) $X$ itself is open, as $K\cup\{\infty\}$ with $K\in\mathcal F$. A union of open sets that includes some $B\cup\{\infty\}$ is again of that form, by upward closure. Intersections follow from closure of $\mathcal F$ under intersections. Each open neighborhood $B\cup\{\infty\}$ of $\infty$ meets $K$, since $B\neq\varnothing$.

(b) $\pi_X(\overline\Delta)\supseteq\pi_X(\Delta)=K$. This set is closed by hypothesis, so it contains $\infty$. So $(\infty,k)\in\overline\Delta$ for some $k$: every $(B\cup\{\infty\})\times V$, with $B\in\mathcal F$ and $V$ an open neighborhood of $k$, meets $\Delta$, so $B\cap V\ne\varnothing$. Thus $k$ is a cluster point of $\mathcal F$, and $K$ is compact by 4.4. (If $K=\varnothing$, it is trivially compact.)

(c) The test space is the filter itself, with one point added at infinity. A net proof would first have to convert the net into its tail filter.

### 4.7. Continuous images, three ways

(a) The sets $f^{-1}(B)$ are nonempty by surjectivity and are closed under intersection, so they form a base. Let $x$ be a cluster point of the filter they generate. For an open neighborhood $V$ of $f(x)$ and $B\in\mathcal G$, the set $f^{-1}(V)$ is a neighborhood of $x$ and so meets $f^{-1}(B)$. Hence $V$ meets $B$, and $f(x)$ is a cluster point of $\mathcal G$.

(b) Given a net $(y_e)$ in $Y$, choose $x_e$ with $f(x_e)=y_e$. Some subnet $(x_{\phi(e')})$ converges to $x$ (4.4), so $(y_{\phi(e')})=(f(x_{\phi(e')}))$ converges to $f(x)$ (1.3). This is a subnet of $(y_e)$, so $Y$ is compact by 4.4(iv).

(c) The filter proof pulls back *sets*, and $f^{-1}(B)$ is defined without any choice. The net proof can also avoid choice with the trick from 1.2: index by all pairs $(e,x)$ with $f(x)=y_e$, preordered by the first entry, and use $x$ as the value. Its image is a subnet of $(y_e)$.

### 4.8. Sequentially compact but not compact

(a) Let $n_1$ be the first index at which the least value of the sequence occurs. Let $n_{k+1}$ be the first index after $n_k$ at which the least value of $\{x_n:n>n_k\}$ occurs. This least value is at least $x_{n_k}$, since it is taken over a smaller set.

(b) The supremum $s$ lies in $[0,\omega_1)$ by 0.5(c). If $s=0$, the sequence is constant. Otherwise, for $a<s$, some term exceeds $a$, and all later terms lie in $(a,s]$. These sets form a neighborhood base at $s$ (0.6).

(c) The open sets $[0,\alpha]$ with $\alpha<\omega_1$ cover $[0,\omega_1)$. A finite subfamily covers only up to its largest $\alpha$, and there is no greatest element.

(d) Let $S$ be the set of $\alpha$ such that $[0,\alpha]$ is covered by finitely many members, and suppose some $\alpha$ is not in $S$. Let $s$ be the least such; then $s>0$. If $s$ is a successor $t^+$, then $[0,s]=[0,t]\cup\{s\}$ and one more member covers $s$. If not, $s$ lies in a member containing some $(a,s]$ with $a<s$, and $[0,s]=[0,a]\cup(a,s]$. Either way $s\in S$, a contradiction. In particular $[0,\omega_1]$ itself is finitely covered.

(e) The set of such $\alpha$ contains $\omega_1$, so it has a least element $c$. If $c=0$, the open set $\{0\}$ meets every member. If $c>0$, take a basic neighborhood $(a,c]$ with $a<c$. By minimality some $B_0\in\mathcal F$ misses $[0,a]$. For each $B\in\mathcal F$, the set $B\cap B_0$ meets $[0,c]$ but not $[0,a]$, so $B$ meets $(a,c]$. Hence $c$ is a cluster point. Unlike (d), this needs no split into successor and limit cases: the least-element principle does all the work.

(f) The tails are nonempty and nested. A point $\gamma$ has the open neighborhood $[0,\gamma]$, which misses the tail beginning at $\gamma^+$. A sequence is bounded by some $\beta<\omega_1$, so it never enters $[\beta,\omega_1)$. The obstruction to compactness is a filter that is not countably generated, and sequences only see countably generated tail filters.

### 4.9. Classical compactness facts, three ways

(a) *Nets.* A net in a closed $F\subseteq K$ has a subnet converging to some $x\in K$ (4.4), and $x\in F$ because $F$ is closed (1.2). *Filters.* A filter on $F$ is a base on $K$ and has a cluster point $x\in K$. Then $x\in\overline B\subseteq F$ for every member $B$, and the neighborhoods $W\cap F$ of $x$ in $F$ meet every member.

(b) *Nets.* If $p\in\overline K$, a net in $K$ tends to $p$ (1.2), and a subnet tends to some $q\in K$. The subnet also tends to $p$, so $p=q\in K$ by 3.5. *Filters.* Take a filter $\mathcal F\ni K$ converging to $p$ (3.4). The sets $B\cap K$ form a filter on $K$, with a cluster point $q\in K$. Then $q$ is a cluster point of $\mathcal F$ in $X$, so a refinement converges to $q$ (4.1); it also converges to $p$, so $p=q$.

(c) *Traditional.* $C$ is compact by 0.2(a), so $f(C)$ is compact by 0.2(c) and closed by 0.2(b). *Nets.* Let $y\in\overline{f(C)}$. Index by pairs $(V,c)$ with $V$ an open neighborhood of $y$, $c\in C$ and $f(c)\in V$, preordered by shrinking $V$, with value $c$. This is directed as in 1.2, and $f(c)\to y$. A subnet converges to some $x\in C$ by (a). Its image tends to $f(x)$ (1.3) and to $y$ (4.2(a)), so $y=f(x)$ by 3.5. *Filters.* The sets $C\cap f^{-1}(V)$, with $V\in\mathcal N(y)$, form a base on the compact set $C$, so they have a cluster point $x\in C$ and a refinement $\mathcal H\to x$. Then $f_*\mathcal H\to f(x)$ (3.2), and $f_*\mathcal H$ contains every $V\in\mathcal N(y)$, so $y=f(x)$.

(d) The inverse of a closed continuous bijection is continuous.

(e) Yes: the pair indexing in (c) avoids choosing preimages, exactly as 1.2 avoids choosing points. Disjoint neighborhoods and unique limits are equivalent by 3.5. The traditional proof of 0.2(b) chooses a separating pair for each point of $K$; that choice can also be avoided by covering $K$ with *all* open sets that have some open neighborhood of $p$ disjoint from them.

### 4.10. The unit interval, three ways

(a) $0\in S$. Let $s=\sup S$, and let $U$ be a member containing $s$, with $(s-\delta,s+\delta)\cap[0,1]\subseteq U$. Some $x\in S$ exceeds $s-\delta$. Adding $U$ to a finite cover of $[0,x]$ covers $[0,\min(s+\delta/2,1)]$. So $\min(s+\delta/2,1)\in S$, which forces $s=1\in S$.

(b) The set $A$ of such $x$ contains $1$ and is upward closed. Given $\varepsilon$, pick $x\in A$ with $x<c+\varepsilon$. If $c-\varepsilon\ge0$, then $c-\varepsilon\notin A$, so some $B_0\in\mathcal F$ misses $[0,c-\varepsilon]$. For $B\in\mathcal F$, the set $[0,x]$ meets $B\cap B_0$, so $B$ meets $(c-\varepsilon,x]$. If $c-\varepsilon<0$, then $[0,x]$ itself lies in $(c-\varepsilon,c+\varepsilon)$. Either way every neighborhood of $c$ meets every member.

(c) The numbers $\sup T_d$ decrease as $d$ increases, and are all at least $c$. Given $\varepsilon$ and $d_0$, choose $d_1$ with $\sup T_{d_1}<c+\varepsilon$ and $d_2\ge d_0,d_1$. Then $c\le\sup T_{d_2}<c+\varepsilon$, so some $e\ge d_2$ has $c-\varepsilon<x_e<c+\varepsilon$. So the net is frequently near $c$.

(d) Completeness enters exactly once in each proof, through a supremum or an infimum; in 4.8(d)–(e) the least-element principle of a well-order plays the same role. Proofs (a) and (b) are the same argument, dualized by complements. Proof (c) is the familiar lim sup. Bolzano–Weierstrass gives sequential compactness only. Passing to compactness needs a metric argument (a Lebesgue number and total boundedness), and in general spaces it fails (4.8).

## Part 5

### 5.1. The dichotomy

(a) A filter cannot contain both a set and its complement. If $B\notin\mathcal U$ and every $C\cap B$ is nonempty, these intersections form a base for a strict refinement containing $B$. So in an ultrafilter some $C\in\mathcal U$ is disjoint from $B$, and $X\setminus B\supseteq C$ is in $\mathcal U$. Conversely, under the dichotomy, any set missing from $\mathcal U$ has its complement in $\mathcal U$, so no refinement can add it. Adding a missing $B$ generates a refinement exactly when $B$ meets every member.

(b) A principal ultrafilter decides each set by whether it contains the point. If an ultrafilter contains a finite set $F$ but none of its singletons, it contains the complement of each singleton, hence $X\setminus F$, which is impossible. If it contains $\{x\}$, it contains the principal ultrafilter at $x$ and so equals it.

### 5.2. Pushforwards, ultranets, and limits

(a) The pushforward is a filter (3.2). The preimages of a set and its complement are complementary, so exactly one of them is in $\mathcal U$.

(b) Eventual membership is membership in the tail filter, so the ultranet condition is the dichotomy.

(c) By refinement: 4.1 gives a refinement converging to $p$, which equals $\mathcal U$. By the dichotomy: a neighborhood not in $\mathcal U$ would have its complement in $\mathcal U$, contradicting clustering. For nets: every cluster point of an ultranet is a limit.

### 5.3. The ultrafilter lemma

(a) The filters containing $\mathcal F$, ordered by inclusion, form a nonempty poset. $\mathcal F$ bounds the empty chain. The union of a nonempty chain contains $X$, omits $\varnothing$ and is upward closed; two of its sets lie in a common chain member, so it contains their intersection. A maximal element is an ultrafilter, because any strict refinement of it would also contain $\mathcal F$.

(b) Apply (a) to the cofinite filter. The resulting ultrafilter contains the complement of every finite set, so it contains no finite set and is not principal.

### 5.4. Ultrafilters see everything

(a) If some $C\in\mathcal F$ had $C\cap(X\setminus B)=\varnothing$, then $C\subseteq B$ and $B\in\mathcal F$. So the sets $C\cap(X\setminus B)$ form a base.

(b) The intersection contains $\mathcal F$. If $B\notin\mathcal F$, extend the filter from (a) to an ultrafilter (5.3). It contains $X\setminus B$, so not $B$.

(c) Refinements of a convergent filter converge. Conversely, if $\mathcal F\not\to p$, some neighborhood $U\notin\mathcal F$, and (a) and 5.3 give an ultrafilter containing $\mathcal F$ and $X\setminus U$, which does not converge to $p$.

(d) If $p$ clusters, extend the refinement from 4.1 to an ultrafilter; it still converges to $p$. Conversely, a limit of an ultrafilter containing $\mathcal F$ is a cluster point of that ultrafilter, hence of the smaller filter $\mathcal F$.

(e) By (c), ultrafilter convergence determines filter convergence, which determines the topology by 3.1.

### 5.5. Compactness via ultrafilters

If $X$ is compact, every ultrafilter has a cluster point (4.4), which is a limit (5.2). Conversely, extend a filter to an ultrafilter (5.3). Its limit is a cluster point of the original filter (4.1), so $X$ is compact by 4.4. On the empty space both conditions hold vacuously.

### 5.6. Every net has a universal subnet

(a) Extend the tail filter to an ultrafilter (5.3), realize the ultrafilter as the tail filter of a subnet (4.3), and note that this subnet is universal (5.2).

(b) If $X$ is compact, the tail filter of a universal net is an ultrafilter (5.2), which converges (5.5). Conversely, every ultrafilter is the tail filter of a net (2.4), which is universal (5.2) and so converges; apply 5.5.

(c) The natural attempt passes to subnets that decide more and more sets, and then needs a "limit" of this process. Zorn's lemma has nothing to act on: the subnets of a net do not form a set (2.5), and "is a subnet of" is not antisymmetric. Quotienting by equal tail filters to repair both problems reinvents filters and refinement. The net statement is a corollary of the filter statement, not a parallel to it.

### 5.7. Ultrafilters as two-valued measures

(a) Disjoint sets cannot both lie in $\mathcal U$. A union lies in $\mathcal U$ when one piece does, and if neither piece does, both complements do, so the complement of the union does. This gives additivity. Conversely, additivity gives $\mu(\varnothing)=0$, monotonicity, $\mu(X\setminus A)=1-\mu(A)$ and subadditivity. So $\{A:\mu(A)=1\}$ is upward closed, closed under intersection (the union of two complements has measure $0$), and satisfies the dichotomy. The two constructions are inverse to each other.

(b) Principal ultrafilters correspond to point masses. For a nonprincipal ultrafilter on $\mathbb N$, every singleton has measure $0$ (5.1), but $\mathbb N$ has measure $1$.

### 5.8. Ultralimits

(a) If $|x_n|\le M$, then $x_*\mathcal U$ is an ultrafilter (5.2) on the compact space $[-M,M]$, so it converges (5.5). The $\varepsilon$-condition is convergence in $\mathbb R$. Uniqueness holds because two distinct limits would give disjoint members of $\mathcal U$.

(b) A nonprincipal ultrafilter contains no finite set (5.1), so it contains every cofinite set. Each $\{n:|x_n-L|<\varepsilon\}$ is cofinite.

(c) Intersect the $\varepsilon$-sets of $x$ and $y$. For products, use $|x_ny_n-LL'|\le|x_n||y_n-L'|+|L'||x_n-L|$. For order: if $x_n\le y_n$ and $L>L'$, take $\varepsilon=(L-L')/2$; the intersection of the two $\varepsilon$-sets would be empty.

(d) The limit is $1$ if the even numbers are in $\mathcal U$ and $-1$ otherwise. The shift changes the sign, so $\lim_{\mathcal U}$ is not shift-invariant.

(e) If a subsequence tends to $c$, each set $\{n:|x_n-c|<\varepsilon\}$ is infinite, so these sets together with the cofinite sets have FIP. Extend to an ultrafilter (4.4, 5.3); it is nonprincipal because it contains the cofinite filter. Conversely, each set $\{n:|x_n-c|<1/k\}$ lies in $\mathcal U$ and is therefore infinite, so we can choose $n_1<n_2<\cdots$ with $|x_{n_k}-c|<1/k$.

## Part 6

### 6.1. Traditional proof I: the tube lemma

(a) Let $\mathcal W$ be an open cover of $X\times K$. For each $x$, the slice $\{x\}\times K$ is homeomorphic to $K$, so finitely many members cover it; let $W_x$ be their union. The tube lemma gives an open $U_x\ni x$ with $U_x\times K\subseteq W_x$. Finitely many $U_x$ cover $X$, and the corresponding finitely many members of $\mathcal W$ cover $X\times K$.

(b) $X_1\times\dots\times X_n$ is homeomorphic to $(X_1\times\dots\times X_{n-1})\times X_n$.

(c) Induction proves the result for each finite $n$, but an infinite product is not reached at any finite stage. Getting there requires an argument that controls all the finite subproducts at once, and that is exactly what the maximality principles in 6.2 and 6.3 supply. Even for countable products, the compactness of every $X^n$ does not by itself give the compactness of $X^{\mathbb N}$.

### 6.2. Traditional proof II: Alexander's subbase lemma

(a) Suppose $X$ is not compact. The open covers with no finite subcover, ordered by inclusion, form a nonempty poset. The union of a nonempty chain is again such a cover, since a finite subfamily of it lies in a single member; any element bounds the empty chain. Zorn gives a maximal $M$. By maximality, for each open $U\notin M$ there is a finite union $A_U$ of members of $M$ with $U\cup A_U=X$. Now let $x\in X$; pick $W\in M$ containing $x$, and $S_1,\dots,S_n\in\mathcal S$ with $x\in S_1\cap\dots\cap S_n\subseteq W$. (If $n=0$, then $W=X$, which is impossible.) If no $S_j$ were in $M$, then $W\cup A_{S_1}\cup\dots\cup A_{S_n}=X$: a point outside every $A_{S_j}$ lies in every $S_j$, hence in $W$. This is a finite subcover from $M$, which is impossible. So some $S_j\in M$, and $M\cap\mathcal S$ covers $X$. By hypothesis it has a finite subcover, which is again a contradiction.

(b) If a factor is empty, the product is empty. Otherwise, let $\mathcal C$ be a cover by cylinders, and let $\mathcal U_i$ consist of the open $U\subseteq X_i$ with $\pi_i^{-1}(U)\in\mathcal C$. If some $\mathcal U_i$ covers $X_i$, finitely many members do, and their cylinders cover the product. Otherwise choose, for each $i$, a point $x_i\in X_i$ not covered by $\mathcal U_i$. Then $(x_i)$ lies in no member of $\mathcal C$, a contradiction. Apply (a).

(c) Zorn's lemma in (a). The choice of the uncovered points $x_i$ in (b).

### 6.3. Tychonoff's theorem by ultrafilters

The empty product is a one-point space, and a product with an empty factor is the empty space; both are compact. Otherwise let $\mathcal U$ be an ultrafilter on the product. Each $(\pi_i)_*\mathcal U$ is an ultrafilter (5.2) and has a limit (5.5). Choose one limit $p_i$ for each $i$. By 3.6, $\mathcal U\to(p_i)$, and 5.5 finishes the proof. If the factors are Hausdorff, the limits are unique (3.5), so the tuple is determined without any choice. The ultrafilter lemma is still used, inside 5.5.

### 6.4. Tychonoff's theorem by universal nets

Take a universal subnet (5.6). Its coordinate nets have pushed-forward tail filters (3.2), which are ultrafilters (5.2). So the coordinate nets are universal and converge (5.6(b)). Choose limits; by 3.6 the subnet converges. By 4.4(iv) the product is compact. Ultrafilters entered through 5.6, which rests on 5.3 and 4.3.

(b) The table summarizes the four proofs.

| Proof | Maximality principle | Coordinates chosen | Finiteness used |
|---|---|---|---|
| 6.1 tube lemma | none | none | only finite products |
| 6.2 Alexander | Zorn, on bad covers | uncovered points $x_i$ | basic sets are finite intersections of cylinders |
| 6.3 ultrafilters | ultrafilter lemma (5.3) | limits $p_i$ (none if Hausdorff) | 3.6 |
| 6.4 universal nets | ultrafilter lemma, via 5.6 and 4.3 | limits $p_i$ | 3.6 |

Proofs 6.2 and 6.3 have the same shape: take a maximal object, then handle the coordinates one at a time. In 6.2 the maximal object is a cover, and the Zorn argument is intertwined with the topology. In 6.3 the maximality was proved once and for all in 5.3, in a form that never mentions topology, and its topological consequence was packaged as 5.5. What remains is three lines. Proof 6.4 adds a layer on top of 6.3, since its maximal object is an ultrafilter disguised as a subnet.

### 6.5. Tychonoff's theorem implies the axiom of choice

(a) With only three open sets, every open cover has a finite subcover. $X_i$ is the complement of the open set $\{\star_i\}$. The point $(\star_i)_i$ is defined without choice.

(b) Each $\pi_i^{-1}(X_i)$ is closed (0.1). For finite $F\subseteq I$, choose $x_i\in X_i$ for $i\in F$; finitely many choices need no axiom. The point equal to $x_i$ on $F$ and $\star_j$ elsewhere lies in $\bigcap_{i\in F}\pi_i^{-1}(X_i)$. The product is compact by hypothesis, and 4.4 (i)⇒(ii) uses no choice. So the total intersection, which is $\prod X_i$, is nonempty.

### 6.6. Topology and the original points

(a) A filter contains $A$ and $B$ exactly when it contains $A\cap B$. The dichotomy gives the complement identity. The other two identities hold because filters contain $D$ and omit $\varnothing$.

(b) The hats cover and are closed under intersection, so they form a basis. Each hat has an open complement by (a), so it is clopen. Distinct ultrafilters disagree on some $A$, and then $\widehat A$ and $\widehat{D\setminus A}$ separate them.

(c) $\widehat{\{d\}}=\{\iota(d)\}$ by 5.1(b). So $\iota$ is injective, its image is discrete, and $\iota$ is an embedding; continuity is automatic on a discrete space. A nonempty hat $\widehat A$ has $A\ne\varnothing$, and $\iota(a)\in\widehat A$ for any $a\in A$, so the image is dense.

### 6.7. An ultrafilter of ultrafilters

$\mathcal U$ contains $D$ and omits $\varnothing$ because $\mathcal W$ is a filter. Since hats preserve inclusion, intersection and complement (6.6), $\mathcal U$ is upward closed, closed under intersection and satisfies the dichotomy. If $\mathcal U\in\widehat A$, then $A\in\mathcal U$, so $\widehat A\in\mathcal W$. Every neighborhood of $\mathcal U$ contains such a hat, so $\mathcal W\to\mathcal U$. Compactness follows from 5.5. No product theorem was used, only the explicit basis.

### 6.8. $\beta D$ inside a cube

(a) An ultrafilter is determined by its members, so the map is injective. The preimages of the cylinders $\{\chi(A)=1\}$ and $\{\chi(A)=0\}$ are $\widehat A$ and $\widehat{D\setminus A}$, so the map is continuous. It sends $\widehat A$ onto the image intersected with $\{\chi(A)=1\}$, so it is open onto its image.

(b) Each $\chi_{\mathcal U}$ satisfies the conditions. Conversely, given such a $\chi$, the family $\{A:\chi(A)=1\}$ contains $D$, omits $\varnothing$ (since $\chi(\varnothing)=1-\chi(D)$), is closed under intersection, and is upward closed ($A\subseteq B$ gives $\chi(A)=\chi(A)\chi(B)$). It satisfies the dichotomy, so it is an ultrafilter. Each condition says that a continuous map into the finite discrete space $\{0,1\}^3$ lands in a given subset, which is a closed condition. The image is an intersection of closed sets.

(c) The cube is compact by Tychonoff, so the image is compact by 0.2(a), and $\beta D$ is homeomorphic to it. Problem 6.7 used only the ultrafilter lemma. Here the factors are Hausdorff, so by the remark in 6.3 the same lemma suffices.

### 6.9. The extension property

(a) $f_*\mathcal U$ is an ultrafilter (5.2) on a compact space, so it converges (5.5), and the limit is unique because $K$ is Hausdorff (3.5).

(b) Let $y=\bar f(\mathcal U)\in V$ with $V$ open, and choose $O$ by 0.2(d). Then $O\in f_*\mathcal U$, so $\mathcal U\in\widehat{f^{-1}(O)}$. For any $\mathcal V$ in this hat, $f_*\mathcal V$ contains $O$, so its limit is in $\overline O\subseteq V$ by 3.4. This hat is a neighborhood of $\mathcal U$ mapped into $V$.

(c) The pushforward of the principal ultrafilter at $d$ is principal at $f(d)$, which converges to $f(d)$. If two continuous extensions differed at a point, disjoint neighborhoods of the two values would give an open set on which they disagree everywhere. That set meets the dense image of $\iota$, where both extensions equal $f$, which is a contradiction.

(d) $\beta D$ is compact (6.7) and Hausdorff (6.6), and every map out of a discrete space is continuous. All cases, including $D=\varnothing$, are covered.

(e) The image of $\iota$ is dense (6.6), so by 1.2 every $\mathcal U$ is the limit of a net $(\iota(d_k))$. If $g$ and $h$ are continuous extensions, then by 1.3, $g(\mathcal U)$ and $h(\mathcal U)$ are both limits of the net $(f(d_k))$, so they are equal by 3.5. This is the analyst's argument, "two continuous functions that agree on a dense set agree everywhere", and it is as short as (c). The traditional argument uses disjoint neighborhoods; this one uses unique limits.

### 6.10. Compact but not sequentially compact

(a) Let $(e_{n_k})$ be a subsequence with $n_1<n_2<\cdots$, and let $A=\{n_{2k}:k\in\mathbb N\}$. Then $e_{n_{2k}}\in\widehat A$, and $e_{n_{2k+1}}\notin\widehat A$ because $n_{2k+1}\notin A$. A limit would lie in the clopen set $\widehat A$ or in its complement, and either set misses infinitely many terms.

(b) $\beta\mathbb N$ is compact (6.7), so 4.4(iv) gives a convergent subnet. If its limit were $e_m$, the open set $\{e_m\}$ would force $\phi(e)=m$ eventually, contradicting $\phi(e)\ge m+1$ eventually. Together with 4.8, this shows that neither compactness nor sequential compactness implies the other.

### 6.11. Ultralimits as extensions

(a) Both are the limit of $x_*\mathcal U$ (5.8, 6.9). The formula $\bar x(e_m)=x_m$ also covers principal points.

(b) Restricting along $\iota$ recovers $x$, so the map is injective. A continuous $h:\beta\mathbb N\to\mathbb R$ has compact, hence bounded, image (0.2(c)). By uniqueness in 6.9, applied with $K$ a compact interval, $h=\overline{h\circ\iota}$. The same uniqueness shows that $\bar x+\bar y$ and $\bar x\bar y$ are the extensions of $x+y$ and $xy$.

## Part 7

### 7.1. Cauchy filters

(a) A Cauchy net for $\varepsilon/2$ has a tail of diameter at most $\varepsilon/2<\varepsilon$. Conversely, a member of diameter less than $\varepsilon$ contains a tail $T_{d_0}$, and indices beyond $d_0$ give values in it.

(b) The ball $B(p,\varepsilon/3)$ is in the filter and has diameter less than $\varepsilon$.

(c) Take $B$ in the filter with diameter less than $\varepsilon/2$. Since $p\in\overline B$, some $q\in B$ has $\rho(q,p)<\varepsilon/2$, so $B\subseteq B(p,\varepsilon)$, and that ball is in the filter.

### 7.2. Completeness

Suppose Cauchy sequences converge and $\mathcal F$ is Cauchy. Choose $B_n\in\mathcal F$ with diameter less than $1/n$, and then choose $x_n\in B_1\cap\dots\cap B_n$; this is a countable choice. For $m,n\ge N$, both $x_m$ and $x_n$ lie in $B_N$, so the sequence is Cauchy, with some limit $p$. Given $B\in\mathcal F$ and $\varepsilon$, choose $N$ with $1/N<\varepsilon/2$ and $\rho(x_N,p)<\varepsilon/2$, and then $y\in B\cap B_N$. Then $\rho(y,p)<\varepsilon$, so $p$ is a cluster point of $\mathcal F$, and 7.1(c) gives $\mathcal F\to p$. Cauchy nets have Cauchy tail filters (7.1(a)), so they converge (3.1(b)). Sequences are nets, which closes the cycle.

### 7.3. Riemann sums as a net

(a) The union of the points of two partitions, with any tags, is an upper bound. Two tagged partitions with the same points but different tags lie above each other, so the preorder is not antisymmetric.

(b) By uniform continuity, choose $\delta$ such that $|s-s'|<\delta$ implies $|f(s)-f(s')|<\varepsilon$. Fix $P_0$ with mesh less than $\delta$. If $Q\ge P_0$, each cell of $P_0$ is a union of cells of $Q$, whose tags are within $\delta$ of the tag of $P_0$ in that cell. So $|S(Q)-S(P_0)|\le\varepsilon(b-a)$, and any two $Q,Q'\ge P_0$ have sums within $2\varepsilon(b-a)$. The net is Cauchy, and $\mathbb R$ is complete, so 7.2 applies.

(c) The preorder $\le'$ is total, hence directed. Let $I$ be the limit from (b). If $\operatorname{mesh}(Q)<\delta$, the estimate in (b) with $Q$ in place of $P_0$ gives $|S(R)-S(Q)|\le\varepsilon(b-a)$ for every refinement $R$ of $Q$. Choosing $R$ far along the first net gives $|S(Q)-I|\le\varepsilon(b-a)$. That holds for every $Q$ beyond any partition of mesh less than $\delta$.

### 7.4. From convergence to topology

(a) Principal ultrafilters contain every neighborhood of their point, refinements of convergent filters converge, and $\mathcal N(p)\subseteq\mathcal F\cap\mathcal G$.

(b) $\varnothing$ is open vacuously, and $X$ belongs to every filter. For a union, a filter converging to a point of the union contains the member containing that point, and hence contains the union. For a finite intersection, intersect the memberships. If $\mathcal F\to p$, then every $\tau$-open set containing $p$ is in $\mathcal F$, so $\mathcal N_\tau(p)\subseteq\mathcal F$.

(c) Suppose the convergence comes from a topology $\sigma$. By 3.1, $U$ is $\sigma$-open exactly when $U\in\mathcal N_\sigma(p)$ for each $p\in U$. Since $\mathcal N_\sigma(p)$ is the least filter converging to $p$, this happens exactly when $U$ is in every filter converging to a point of $U$, that is, when $U$ is $\tau$-open. So $\sigma=\tau$. The converse is immediate. This parallels 1.4(b): there, sequences produced a topology whose sequence convergence agreed with the original, but the topology changed. Here, a nontopological convergence produces a topology whose convergence is strictly larger than the original.

### 7.5. Almost-everywhere convergence is not topological

(a) If $x_n\not\to x$, some neighborhood $U$ of $x$ misses a subsequence, and no further subsequence of it converges to $x$.

(b) The intervals of each generation cover $[0,1]$, so $f_n(t)=1$ infinitely often. For $m\ge2$, each $t$ lies outside some interval of generation $m$, so $f_n(t)=0$ infinitely often. Each generation is finite, so the interval lengths tend to $0$ along any subsequence. Pick a further subsequence $n_j$ with lengths at most $2^{-j}$. The set of $t$ lying in infinitely many of the chosen intervals is contained in $\bigcup_{j\ge J}I_{n_j}$, which has measure at most $2^{1-J}$, for every $J$. Off this null set, $f_{n_j}(t)$ is eventually $0$.

(c) In such a topology, every subsequence of $(f_n)$ would have a further subsequence converging to $0$, so $f_n\to0$ by (a). That means $f_n\to0$ almost everywhere, contradicting (b). The same argument works for equivalence classes of functions.

## Epilogue

### E.1. The dictionary

| Net language | Filter language | Settled in |
|---|---|---|
| the net $(x_d)_{d\in D}$ | its tail filter | 2.1 |
| eventually in $B$ | $B$ is a member | 2.1 |
| two nets that "do the same thing" | equal tail filters | 2.4 |
| converges to $p$ | $\mathcal N(p)\subseteq\mathcal F$ | 3.1 |
| the image net $(f(x_d))$ | $f_*\mathcal F$ | 3.2 |
| frequently in $B$ | $B$ meets every member | 4.1 |
| cluster point | $p\in\bigcap_{B\in\mathcal F}\overline B$ | 4.1 |
| subnet | refinement $\mathcal G\supseteq\mathcal F$ | 4.3 |
| universal net | ultrafilter | 5.2 |
| every net has a universal subnet | the ultrafilter lemma | 5.6 |
| Cauchy net | Cauchy filter | 7.1 |

Two rows are not mere translations. "Subnet ↔ refinement" holds only up to tail filters, and it needs the construction in 4.3; the three subnet conventions disagree as nets but agree as filters. "Every net has a universal subnet" has no proof within net language; it is derived from 5.3.

### E.2. The proof ledger

"Choice" means choosing points; "max." means Zorn's lemma or the ultrafilter lemma; "Hausdorff" names the form in which it is used.

| Theorem | Proof | Choice | Max. | Subnet | Products | Hausdorff |
|---|---|---|---|---|---|---|
| Maps into products | traditional 0.1(c) | – | – | – | – | – |
| | filters 3.7(b) | – | – | – | 3.7(a) | – |
| | nets 3.7(d) | – | – | – | per coordinate | – |
| Continuous images | traditional 0.2(c) | – | – | – | – | – |
| | filters 4.7(a) | – | – | – | – | – |
| | nets 4.7(b) | preimages (avoidable) | – | yes | – | – |
| Closed subsets | traditional 0.2(a) | – | – | – | – | – |
| | nets / filters 4.9(a) | – | – | nets only | – | – |
| Compact subsets closed | traditional 0.2(b) | separating sets (avoidable) | – | – | – | disjoint nbhds |
| | nets / filters 4.9(b) | – | – | nets only | – | unique limits |
| Closed maps | traditional 4.9(c) | via 0.2(b) | – | – | – | disjoint nbhds |
| | nets / filters 4.9(c) | – | – | nets only | – | unique limits |
| Closed projections | tube lemma 4.5(c) | – | – | – | – | – |
| | filters 4.5(b) | – | – | – | – | – |
| | nets 4.5(a) | – | – | yes | 3.6 | – |
| $[0,1]$ compact | all three, 4.10 | – | – | – | – | – |
| $[0,\omega_1]$ compact | traditional 4.8(d) | – | – | – | – | – |
| | filters 4.8(e) | – | – | – | – | – |
| Tychonoff | tube lemma 6.1 (finite only) | – | – | – | – | – |
| | Alexander 6.2 | uncovered points | Zorn | – | – | – |
| | ultrafilters 6.3 | limits | 5.3 | – | 3.6 | – |
| | universal nets 6.4 | limits | 5.3 | yes | 3.6 | – |
| $\beta D$ compact | Tychonoff 6.8 | – | via Tychonoff | – | yes | – |
| | filters 6.7 | – | 5.3 via 5.5 | – | – | – |
| Unique extensions | traditional 6.9(c) | – | – | – | – | disjoint nbhds |
| | nets 6.9(e) | – | – | – | – | unique limits |

The traditional proof is best when the theorem concerns a single map and preimages do all the work: maps into products and continuous images. The net proof is best when an analyst's intuition is already a net argument: lim sup in 4.10(c), and density in 6.9(e). The filter proof is best, or the only reasonable one, when the argument needs a maximal object or builds a space: Tychonoff's theorem, $\beta D$, and 4.6. A subnet never made a proof shorter.

### E.3. Nets are not redundant

Nets earned their place wherever indices did real work: selecting witnesses without a choice function (1.2, 4.2), modelling unordered sums and Riemann sums in the form analysts already use (1.7, 7.3), and giving a concrete picture of "the same indices in both coordinates" (4.5(a)). But in each case the indices were scaffolding that 2.4 can rebuild from the filter, and 2.5 shows that the scaffolding cannot even be collected into a set. Wherever a proof needed maximality, a space built from convergence data, or points that are themselves limits, the work happened in filter language: 4.6, 5.3–5.6, 6.7 and 7.4. Traditional open-cover proofs remain the fastest for statements about one map and its preimages (0.1(c), 0.2(c)). But when they need a maximal object, as in Alexander's lemma (6.2), they become a disguised filter argument with the topology still attached; 6.3 separates the two. In short, think with nets and prove with filters, and remember that the filter is the invariant: it is what remains when the choice of indexing is forgotten.
