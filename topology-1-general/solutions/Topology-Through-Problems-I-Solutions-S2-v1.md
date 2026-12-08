# *Topology Through Problems, Volume I*: Hints and Condensed Solutions, Chapters 4–6 (batch S2, v1)

*Solutions batch S2: "Why nets and filters" and Chapters 4–6, the first three chapters of Part II. Final assembly concatenates the batches into* `Topology-Through-Problems-I-Hints-and-Solutions-v1.md`*. Written by a separate solutions agent (outline §10), 2026-12-08.*

**How to use this batch.** Each entry gives a *Hint* (read it first) and a condensed *Solution*: every idea and construction is there, and routine verifications are left for you to expand. The Three proofs problem 6.7 gives each proof and a short *Comparison*. A Comparison records the points the problem is aiming at; your own comparison may find others. Choice is flagged as in the book: each solution says which form of choice it uses, or that it uses none.

**Coverage.** Every ★★ and ★★★ problem, and every Two, Three and Four proofs problem, has a full entry. Parts I–II have no prerequisite problems. The ★ problems and the one-line Exits 4–6 get short entries too, adapted from the *Nets and Filters* companion, because Part II's problems build on one another. The Bridges and the Worked example in Chapter 6 are checked in the text and need no entries.

**Source.** This batch adapts the author's *Nets and Filters* companion (v2). Its hints and solutions are renumbered by the map in the outline, Part II: NF Part $p$ becomes Chapter $p+3$, in the same order. References to NF Part 0 become references to the toolkit and Part I: NF 0.1 → 2.2 (and 2.1(b) for initial topologies), 0.2(a)–(c) → 3.4(a), 0.2(d) → 3.4(b), 0.3 → T2, 0.4 → T1, 0.5 → T3, 0.6 → 1.5. New entries cover the guided parts the book added (4.2(a)–(c), 4.3(b), 6.4(a)–(b), 6.6(c)–(e), 6.7(a) for nets), and some companion proofs are expanded where they were too terse to expand.

| *Nets and Filters* | Here | | *Nets and Filters* | Here |
|---|---|---|---|---|
| 1.1–1.7 | 4.1–4.7 | | 3.1–3.7 | 6.1–6.7 |
| 2.1–2.5 | 5.1–5.5 | | E.1 (dictionary) | 10.6; the table is also below |

**Errata.** None found in Chapters 4–6; see `Topology-Through-Problems-I-Errata-S2-v1.md`. Every statement and guided step in this batch was checked and works as stated.

---

## Why nets and filters: the completed dictionary

"Why nets and filters" promises the completed dictionary in this file. Here it is, with the "Settled in" column in this book's numbering. The rows for Chapters 5 and 6 are proved in the entries below; the later rows are proved in the entries for Chapters 7, 8 and 10, and Problem 10.6 asks for the table again.

| Net language | Filter language | Settled in |
|---|---|---|
| the net $(x_d)_{d\in D}$ | its tail filter $\mathcal T$ | 5.1 |
| eventually in $B$ | $B\in\mathcal T$ | 5.1 |
| two nets that "do the same thing" | equal tail filters | 5.4 |
| converges to $p$ | $\mathcal N(p)\subseteq\mathcal T$ | 6.1 |
| the image net $(f(x_d))$ | $f_*\mathcal T$ | 6.2 |
| frequently in $B$ | $B$ meets every member of $\mathcal T$ | 7.1 |
| cluster point | every neighborhood of $p$ meets every member; equivalently $p\in\bigcap_{B\in\mathcal T}\overline B$ | 7.1 |
| subnet | a refinement $\mathcal G\supseteq\mathcal T$ | 7.3 |
| universal net | ultrafilter | 8.2 |
| every net has a universal subnet | the ultrafilter lemma | 8.6 |
| Cauchy net | Cauchy filter | 10.1 |

Two rows are more than translations. "Subnet ↔ refinement" holds only up to tail filters, and it needs the construction of 7.3: the three subnet conventions disagree as nets but agree as filters. "Every net has a universal subnet" has no proof inside net language; 8.6 derives it from the ultrafilter lemma 8.3.

---

## Chapter 4. Sequences miss points

**4.1.** *Hint:* A basic neighborhood of $\mathbf 1$ tests only finitely many coordinates. A sequence of finite-support points involves only countably many coordinates in total.

*Solution:* (a) A basic open set containing $\mathbf 1$ has the form $\{x:x_i=1\text{ for }i\in F\}$ with $F\subseteq I$ finite (2.2(a), with $\{0,1\}$ discrete), and $\mathbf 1_F\in A$ lies in it. Apply 1.2(a).

(b) Let $(a_n)$ be a sequence in $A$. The union $U=\bigcup_n\operatorname{supp}a_n$ is a countable union of finite sets, so it is countable (T2; *countable choice*). Since $I$ is uncountable, some $i\notin U$. The open set $\{x:x_i=1\}$ contains $\mathbf 1$ and no $a_n$, so $a_n\not\to\mathbf 1$.

(c) The finite subsets of $I$ are directed by inclusion. A basic neighborhood of $\mathbf 1$ testing the finite set $F$ contains every $\mathbf 1_G$ with $G\supseteq F$, so the net is eventually in it.

*Remark (why the choice tag is honest).* Without countable choice, a countable union of two-element sets need not be countable (Russell's "socks"). If $I=\bigcup_nP_n$ is such a union, then $a_n=\mathbf 1_{P_1\cup\dots\cup P_n}$ is a sequence in $A$ converging to $\mathbf 1$, and (b) fails. So the use of T2 in (b) cannot be removed.

**4.2.** *Hint:* For an upper bound of two pairs, use the intersection of the two neighborhoods; it meets $A$, and you only need to know that a point exists. For convergence, start from a pair whose neighborhood is the given one.

*Solution:* (a) Let $(x_d)$ be a net in $A$ converging to $p$, and let $N$ be a neighborhood of $p$. The net is eventually in $N$, so some $x_d$ lies in $A\cap N$. Every neighborhood of $p$ meets $A$, so $p\in\overline A$ by 1.2(a).

(b) Let $D$ be the set of pairs $(U,a)$ with $U$ an open neighborhood of $p$ and $a\in A\cap U$, preordered by $(U,a)\le(V,b)$ when $V\subseteq U$. This relation is reflexive and transitive. The set $D$ is nonempty: $p\in\overline A$ forces $A\neq\varnothing$, and $(X,a)\in D$ for every $a\in A$. Given $(U,a)$ and $(V,b)$, the set $U\cap V$ is an open neighborhood of $p$, so it meets $A$ (1.2(a)); for any $c\in A\cap U\cap V$, the pair $(U\cap V,c)$ lies above both. This asserts only that an upper bound *exists*, so nothing is chosen. Put $x_{(U,a)}=a$. If $N$ is a neighborhood of $p$, it contains an open $W\ni p$, and some $(W,a_0)\in D$ exists. Every $(V,b)\ge(W,a_0)$ has $b\in V\subseteq W\subseteq N$. So the net is eventually in $N$, and it converges to $p$.

(c) Choosing one point $a_U\in A\cap U$ for every open neighborhood $U$ is a choice function on the family $\{A\cap U\}$: an application of the axiom of choice, for a family that may be uncountable. (When $p$ has a countable neighborhood base, countably many choices suffice: 4.5(b).) Indexing by *all* pairs turns every candidate into an index, so the net never has to pick one. The same device recurs in 5.4, 7.2(b), 7.3(b) and 7.9(e). The preorder is not a partial order when some $A\cap U$ has two points $a\neq a'$: then $(U,a)\le(U,a')\le(U,a)$.

*No choice is used in 4.2.*

**4.3.** *Hint:* For (b), push a net from 4.2 forward.

*Solution:* (a) Let $f$ be continuous, $x_d\to p$, and $W$ a neighborhood of $f(p)$. It contains an open $V\ni f(p)$, and $f^{-1}(V)$ is an open neighborhood of $p$. The net is eventually in $f^{-1}(V)$, so $(f(x_d))$ is eventually in $V\subseteq W$.

(b) Suppose $f$ preserves net limits, and let $A\subseteq X$ and $p\in\overline A$. By 4.2(b) some net in $A$ converges to $p$. Its image is a net in $f(A)$ converging to $f(p)$, so $f(p)\in\overline{f(A)}$ by 4.2(a). Hence $f(\overline A)\subseteq\overline{f(A)}$, and $f$ is continuous by 1.3(a)(iv).

*Alternative (the companion's route).* If $V$ is open and $f^{-1}(V)$ is not open, pick $p\in f^{-1}(V)$ with no open neighborhood inside $f^{-1}(V)$. Then $p\in\overline{X\setminus f^{-1}(V)}$, and 4.2 gives a net in $X\setminus f^{-1}(V)$ converging to $p$. Its image never enters the open neighborhood $V$ of $f(p)$. The prescribed route (b) is the same argument, routed through the closure form of continuity.

**4.4.** *Hint:* (a) The coordinates of a convergent sequence are eventually constant. (b) If a sequence visits $S$ infinitely often, extract the subsequence of those visits. (c) One topology is finer than the other, and sequentially open sets are defined by sequences.

*Solution:* (a) Let $s_n\in S$ and $s_n\to x$. Each projection $\pi_i$ is continuous into the discrete space $\{0,1\}$, so $\pi_i(s_n)$ is eventually equal to $x_i$. The union $U=\bigcup_n\operatorname{supp}s_n$ is countable (T2; *countable choice*), and for $i\notin U$ every $s_n(i)=0$, so $x_i=0$. Hence $\operatorname{supp}x\subseteq U$ is countable, and $x\in S$. But $S$ is not closed: $S\supseteq A$, so $\mathbf 1\in\overline A\subseteq\overline S$ by 4.1(a), while $\mathbf 1\notin S$ because $I$ is uncountable.

(b) The sets $\varnothing$ and $X$ are sequentially open. A sequence converging to a point of a union $\bigcup U_\alpha$ converges to a point of some $U_\alpha$, so it is eventually in $U_\alpha$, hence in the union. For $U\cap V$, take the larger of the two thresholds. Now let $x_n\to x$ with $x\notin S$. If $(x_n)$ were not eventually in $X\setminus S$, then $x_n\in S$ for infinitely many $n$; listing those $n$ in increasing order gives a subsequence (no choice is needed). It lies in $S$ and converges to $x$, so $x\in S$ by (a), a contradiction. So $X\setminus S$ is sequentially open.

(c) Every open set is sequentially open, by the definition of convergence, so the sequentially open topology $\tau_{\mathrm{seq}}$ is finer than the original $\tau$. Hence a $\tau_{\mathrm{seq}}$-convergent sequence is $\tau$-convergent, with the same limit. Conversely, if $x_n\to x$ in $\tau$, then $(x_n)$ is eventually in every $\tau_{\mathrm{seq}}$-open set containing $x$, by the definition of sequentially open. So the two topologies have the same convergent sequences and the same limits. They differ, because $X\setminus S$ is $\tau_{\mathrm{seq}}$-open but not $\tau$-open, by (a).

*Connection.* Problem 6.1(d) shows that nets and filters, unlike sequences, determine the topology. Problem 10.4 builds a topology from a convergence in the same way as (b), and its comparison with this problem is asked in 10.4(c).

**4.5.** *Hint:* (a) Intersect the first $n$ members. (b), (c) Pick one point from each member of a decreasing base.

*Solution:* (a) Replace $V_n$ by $V_1\cap\dots\cap V_n$; these are neighborhoods, they decrease, and each contains a $V_n$ of the old base, so they still form a base.

(b) If $p\in\overline A$, choose $a_n\in A\cap V_n$, with $(V_n)$ decreasing (*countable choice*). A neighborhood of $p$ contains some $V_N$, which contains $a_n$ for all $n\ge N$; so $a_n\to p$. The converse holds for any net (4.2(a)).

(c) The forward direction is 4.3(a), pointwise: it uses only continuity at $p$. If $f$ is not continuous at $p$, some neighborhood $W$ of $f(p)$ has $f^{-1}(W)$ not a neighborhood of $p$, so no $V_n$ lies inside $f^{-1}(W)$. Choose $x_n\in V_n\setminus f^{-1}(W)$ (*countable choice*). Then $x_n\to p$, but $f(x_n)\notin W$ for every $n$.

(d) The balls $B(p,1/n)$ form a countable base (3.7(a)). With this base, (b) is exactly the argument of Exit 3(b); what the metric supplied there was only a countable, decreasing neighborhood base.

(e) By 4.1(a)–(b), $\mathbf 1\in\overline A$ but no sequence in $A$ converges to $\mathbf 1$. By (b), $\mathbf 1$ has no countable neighborhood base. (So $\{0,1\}^I$ is not first countable, and hence not metrizable, for uncountable $I$; Problem 12.1(c) uses this.)

**4.6.** *Hint:* (b) A countable subset of $[0,\omega_1)$ has a strict upper bound (T3(c)).

*Solution:* (a) By 1.5(b), the sets $(\alpha,\omega_1]$ with $\alpha<\omega_1$ form a neighborhood base at $\omega_1$. Each contains the successor $\alpha+1$, which lies in $[0,\omega_1)$ by T3(d). So every neighborhood of $\omega_1$ meets $[0,\omega_1)$.

(b) The set of terms of a sequence in $[0,\omega_1)$ is countable, being an image of $\mathbb N$ (T2(b), no choice). By T3(c) it has a strict upper bound $\beta<\omega_1$ (*countable choice*, through T2). The neighborhood $(\beta,\omega_1]$ of $\omega_1$ contains no term, so the sequence does not converge to $\omega_1$. By (a) and 4.5(b), $\omega_1$ has no countable neighborhood base.

(c) The index set $[0,\omega_1)$ is nonempty and totally ordered, hence directed. Given a basic neighborhood $(\alpha,\omega_1]$, every index $\gamma\ge\alpha+1$ lies in it. So the net converges to $\omega_1$.

*Connection.* The long line is the second running example: 7.8 shows that $[0,\omega_1)$ is sequentially compact but not compact, and 7.8(f) explains, as here, that sequences only see countably generated tail filters.

**4.7.** *Hint:* (a) The net is increasing. (b) Compare $s_{F_0}$ with $s_{F_0\cup\{i\}}$. (c) Bound the sums over finite sets disjoint from a fixed $F_0$, splitting into positive and negative terms. (d) Use (c).

*Solution:* (a) If $a_i\ge0$, then $F\subseteq G$ implies $s_F\le s_G$. If $S=\sup_Fs_F<\infty$, then for $\varepsilon>0$ pick $F_0$ with $s_{F_0}>S-\varepsilon$; every $F\supseteq F_0$ has $S-\varepsilon<s_F\le S$. So the net converges to $S$. Conversely, if it converges to $s$, there is $F_0$ with $s_F<s+1$ for all $F\supseteq F_0$, and then every finite $G$ has $s_G\le s_{G\cup F_0}<s+1$. Limits in $\mathbb R$ are unique, so the sum is the supremum.

(b) Choose $F_0$ with $|s_F-s|<\varepsilon/2$ for all $F\supseteq F_0$. For $i\notin F_0$, $|a_i|=|s_{F_0\cup\{i\}}-s_{F_0}|<\varepsilon$. So $\{i:|a_i|\ge\varepsilon\}\subseteq F_0$ is finite. The set of $i$ with $a_i\ne0$ is $\bigcup_n\{i:|a_i|\ge1/n\}$, a countable union of finite sets, hence countable (T2; *countable choice*: one needs an enumeration of each of the finite sets, and $I$ carries no order to supply them).

(c) *(Harder.)* "Only if": choose $F_0$ with $|s_F-s|<1$ for all $F\supseteq F_0$. For finite $G$ disjoint from $F_0$, $|s_G|=|s_{F_0\cup G}-s_{F_0}|<2$. Apply this to $G^+=\{i\in G:a_i>0\}$ and to $G^-=\{i\in G:a_i<0\}$: $\sum_G|a_i|=s_{G^+}-s_{G^-}<4$. So every finite $F$ has $\sum_F|a_i|\le\sum_{F_0}|a_i|+4$, and $(|a_i|)$ is summable by (a). "If": put $a_i^+=\max(a_i,0)$ and $a_i^-=\max(-a_i,0)$. Both families are dominated by $|a_i|$, so they are summable by (a), with sums $P$ and $N$. Their nets are increasing, so for $\varepsilon>0$ there is one finite $F_0$ (the union of a set for $a^+$ and a set for $a^-$) with $\sum_Fa_i^+$ within $\varepsilon$ of $P$ and $\sum_Fa_i^-$ within $\varepsilon$ of $N$ for all $F\supseteq F_0$. Then $|s_F-(P-N)|<2\varepsilon$.

(d) $\sum_n1/n=\infty$, so $(|(-1)^n/n|)$ is not summable by (a), and $((-1)^n/n)$ is not summable by (c). The series converges by the alternating series test (to $-\log2$), but its sum depends on the order of the terms: by Riemann's rearrangement theorem, rearrangements converge to every real number. The net of finite partial sums sees no order, which is why it has no limit here; the proof is (c).

(e) Given $\varepsilon>0$, choose $F_0$ with $|s_F-s|<\varepsilon$ for $F\supseteq F_0$. Every $n\ge\max F_0$ (any $n$ if $F_0=\varnothing$) has $\{1,\dots,n\}\supseteq F_0$, so $\bigl|\sum_{k\le n}a_k-s\bigr|<\varepsilon$. In Chapter 7's language, $n\mapsto\{1,\dots,n\}$ is order-preserving with cofinal image, so the partial sums form a subnet (even in Willard's sense), and a subnet of a convergent net converges to the same limit (7.2(a)).

*Connection.* Analysis Book I cites this problem (as *Nets and Filters* 1.7). Part (c) says that unordered summability is absolute convergence; for families in an infinite-dimensional Banach space the analogue of (c) fails (summable does not imply absolutely summable), which is why the net definition is the useful one there.

**Exit 4.** *Solution:* In 4.2(a) the net was used only through "eventually in $N$" for each neighborhood $N$ of $p$, followed by one term in $A\cap N$. In 4.2(b) the constructed net was shown to be eventually in each open neighborhood $W$ of $p$ (its tail at $(W,a)$ is exactly $A\cap W$). In 4.3(a) the net was used only through "eventually in $f^{-1}(V)$", for open $V\ni f(p)$, and 4.3(b) uses only 4.2. So every proof tested the net against the members of $\mathcal N(p)$ and of the filters they generate, exactly as Exit 3(b) tested its sequence only against the balls $B(x,1/n)$. The record "which sets is the net eventually in" is the tail filter of Chapter 5.

---

## Chapter 5. The information a net carries

**5.1.** *Hint:* To show closure under intersection, find one base member inside both witnesses.

*Solution:* (a) Let $\mathcal B$ be a filter base and $\mathcal F$ the family of supersets of its members. $X\in\mathcal F$ because $\mathcal B\ne\varnothing$; $\varnothing\notin\mathcal F$ because members of $\mathcal B$ are nonempty; $\mathcal F$ is upward closed by definition. If $A_1\supseteq B_1$ and $A_2\supseteq B_2$ with $B_1,B_2\in\mathcal B$, some $B_3\in\mathcal B$ lies in $B_1\cap B_2\subseteq A_1\cap A_2$. Any filter containing $\mathcal B$ contains all supersets of its members, so $\mathcal F$ is the smallest.

(b) Each tail $T_d$ contains $x_d$, and there are tails because $D\neq\varnothing$. If $e\ge d_1,d_2$, then $T_e\subseteq T_{d_1}\cap T_{d_2}$ by transitivity. So the tails form a filter base. A net is eventually in $B$ exactly when some tail lies in $B$, so the generated filter is the tail filter.

**5.2.** *Hint:* Compare the actual sets of tail values rather than their positions.

*Solution:* (a) Every tail of either sequence is a set $\{1/n,1/(n+1),\dots\}$, and every such set is a tail of both (for the doubled sequence, at positions $2n-1$ and $2n$). Same tails, same tail filter.

(b) $(0,1)$ contains every term from the second on, so it belongs. The set $E=\{1/2,1/4,\dots\}$ misses every term $1/(2k+1)$, and $\mathbb R\setminus E$ misses every term $1/(2k)$, so neither contains a tail and neither belongs. In particular the tail filter is not an ultrafilter (8.1): it decides neither $E$ nor its complement.

**5.3.** *Hint:* Test the singleton $\{0\}$.

*Solution:* (a) $\{0\}$ belongs to the tail filter of the constant sequence but not to that of $(1/n)$, which has no term equal to $0$. Neither sequence has a limit $p\ne0$: disjoint intervals around $p$ and $0$ show that neither is eventually near $p$ (or use 1.6(a)).

(b) A limit is a statement about eventual membership in neighborhoods, so equal tail filters force equal limits. The converse fails because the tail filter also records membership in sets that are not neighborhoods of anything relevant, such as $\{0\}$. The Worked example in Chapter 6 shows a map whose pushforward separates three filters with the same limits.

**5.4.** *Hint:* The index $(B,c)$ lies above $(B,b)$ for every $c\in B$.

*Solution:* (a) The index set is nonempty: $X\in\mathcal F$ and $X\neq\varnothing$ (there are no filters on $\varnothing$), so $(X,b)$ is an index for any $b\in X$. Given $(B,b)$ and $(C,c)$, the set $B\cap C$ lies in $\mathcal F$ and is nonempty; for any $x\in B\cap C$, $(B\cap C,x)$ is above both. Again only existence is used: no choice. It is a partial order only when $X$ is a single point. If $b\ne b'$ in $X$, then $(X,b)\le(X,b')\le(X,b)$; and if $X=\{x\}$, the only index is $(X,x)$.

(b) The values at indices $(C,c)\ge(B,b)$ are points $c\in C\subseteq B$. Conversely, each $c\in B$ is the value at $(B,c)\ge(B,b)$. So the tail at $(B,b)$ is exactly $B$.

(c) By (b), the tails are exactly the members of $\mathcal F$. The tail filter consists of the supersets of tails (5.1(b)), and $\mathcal F$ is upward closed, so the tail filter is $\mathcal F$.

(d) Every tail filter is a filter (5.1), and (c) realizes every filter. The representing net is not unique: 5.2 gives two different nets with the same tail filter, and the net of 4.2(b) for $A=X$ and the net of this problem for $\mathcal F=\mathcal N(p)$ both have tail filter $\mathcal N(p)$ (Exit 5).

**5.5.** *Hint:* (c) If all nets formed a set, consider the union of all their index sets.

*Solution:* (a) The index set of 5.4 is a set of pairs $(B,b)$ with $B\subseteq X$ and $b\in X$, so it is a subset of $\mathcal P(X)\times X$.

(b) "Has the same tail filter" is an equivalence relation on nets in $X$, and a class is determined by its common tail filter. Every filter is a tail filter (5.4), so the classes correspond bijectively to the filters on $X$, a subset of $\mathcal P(\mathcal P(X))$; by (a), every class contains a net indexed by a subset of $\mathcal P(X)\times X$. (Each class is itself a proper class, by (c); "correspond bijectively" is a statement about the assignment net $\mapsto$ tail filter, whose fibers are the classes. The representatives of (a), indexed inside one fixed set, form a set and meet every class.)

(c) The relation "$s\le t$ for all $s,t$" is reflexive and transitive, and any element is an upper bound of any two, so $S$ is directed. Fix $x_0\in X$; the constant net $S\to X$ at $x_0$ is a net in $X$. Suppose a set $N$ contained every net in $X$. By replacement, $Z=\bigcup\{\operatorname{dom}n:n\in N\}$ is a set. For an arbitrary set $T$, the constant net indexed by $S=\{T\}$ is in $N$, so $T\in Z$. Then $Z$ contains every set, and $\{T\in Z:T\notin T\}$ gives Russell's paradox. The hypothesis $X\ne\varnothing$ is needed: there are no nets in $\varnothing$, since a directed set is nonempty, and the nets in $\varnothing$ form the empty set.

*Connection.* This is the precise sense of the first of the five senses ("filters are intrinsic"), and it is why the attempt in 8.6(c) to apply Zorn's lemma to subnets has nothing to act on.

**Exit 5.** *Solution:* $\mathcal N(p)$ is a filter (6.1(a)). A neighborhood base $\mathcal V$ at $p$ is nonempty (the neighborhood $X$ contains a member), its members are nonempty (they contain $p$), and $V_1\cap V_2$ is a neighborhood, so it contains a member: $\mathcal V$ is a filter base, and its supersets are exactly the neighborhoods. Conversely, a filter base generating $\mathcal N(p)$ consists of neighborhoods, and every neighborhood contains a member. So the two notions coincide. The net of 5.4 is indexed by the pairs $(N,x)$ with $N$ a neighborhood of $p$ and $x\in N$, with value $x$; the net of 4.2(b) for $A=X$ is indexed by the pairs $(U,a)$ with $U$ *open*. The tail of the first at $(N,x)$ is $N$ (5.4(b)), and the tail of the second at $(U,a)$ is $U$ (Exit 4). Open neighborhoods and neighborhoods generate the same filter, so both nets have tail filter $\mathcal N(p)$: two different nets, with different index sets, doing the same thing.

---

## Chapter 6. Topology in filter language

**6.1.** *Hint:* The neighborhood filter itself converges; use it to show that no smaller filter does.

*Solution:* (a) $X\in\mathcal N(p)$, $\varnothing\notin\mathcal N(p)$ (neighborhoods contain $p$), and $\mathcal N(p)$ is upward closed. If $N_1\supseteq U_1\ni p$ and $N_2\supseteq U_2\ni p$ with $U_i$ open, then $N_1\cap N_2\supseteq U_1\cap U_2\ni p$. By definition $\mathcal F\to p$ means $\mathcal N(p)\subseteq\mathcal F$, so $\mathcal N(p)\to p$ and it lies inside every filter converging to $p$.

(b) The net converges to $p$ exactly when it is eventually in every neighborhood of $p$, that is, when every neighborhood lies in its tail filter $\mathcal T$, that is, when $\mathcal N(p)\subseteq\mathcal T$.

(c) An open $U$ is a neighborhood of each of its points. Conversely, if $U\in\mathcal N(p)$ for each $p\in U$, then each $p\in U$ lies in some open subset of $U$, so $U$ is the union of all open subsets of $U$ (no choice: take the union of all of them), hence open.

(d) Filter convergence determines each $\mathcal N(p)$, as the least filter converging to $p$ by (a), and then the open sets by (c). For nets: a filter $\mathcal F$ is the tail filter of the net of 5.4, which converges to $p$ exactly when $\mathcal F$ does, by (b). So net convergence determines filter convergence, and hence the topology. By 4.4(c), sequences do not: they cannot distinguish $\tau$ from $\tau_{\mathrm{seq}}$.

**6.2.** *Hint:* Preimages commute with intersections. For the converse, if $f_*\mathcal N(p)\to f(p)$, pull back each open neighborhood of $f(p)$.

*Solution:* (a) Preimages preserve the whole space, the empty set, inclusions and finite intersections, so $f_*\mathcal F$ is a filter. $B\in(g\circ f)_*\mathcal F$ iff $f^{-1}(g^{-1}(B))\in\mathcal F$ iff $g^{-1}(B)\in f_*\mathcal F$ iff $B\in g_*f_*\mathcal F$. The net $(f(x_d))$ is eventually in $B$ exactly when $(x_d)$ is eventually in $f^{-1}(B)$, so its tail filter is $f_*$ of the tail filter of $(x_d)$.

(b) If $f$ is continuous and $\mathcal F\to p$, then for open $V\ni f(p)$, $f^{-1}(V)$ is an open neighborhood of $p$, so it lies in $\mathcal F$, and $V\in f_*\mathcal F$. Upward closure gives $\mathcal N(f(p))\subseteq f_*\mathcal F$. Conversely, apply the hypothesis to $\mathcal N(p)\to p$: for each neighborhood $W$ of $f(p)$, $f^{-1}(W)\in\mathcal N(p)$. That is continuity at $p$, for every $p$; equivalently, for open $V$ the set $f^{-1}(V)$ is a neighborhood of each of its points, hence open by 6.1(c).

**6.3.** *Hint:* (a) When is $(U\cap E)\setminus\{a\}$ empty? (c) Pushforward is monotone: $\mathcal G\subseteq\mathcal G'$ implies $f_*\mathcal G\subseteq f_*\mathcal G'$. Try $g$ constant. (d) If $g_*\mathcal F\not\to L$, pick points from a decreasing base that avoid one fixed preimage. (e) Use $\mathcal F=\mathcal N^*_E(a)$, and watch the finitely many terms that may equal $a$.

*Solution:* (a) $E$ is a member (take $U=X$), the family is upward closed in $E$ by definition, and $\bigl((U\cap E)\setminus\{a\}\bigr)\cap\bigl((V\cap E)\setminus\{a\}\bigr)=\bigl((U\cap V)\cap E\bigr)\setminus\{a\}$. The family omits $\varnothing$ exactly when every $(U\cap E)\setminus\{a\}$ is nonempty, that is, when every neighborhood of $a$ meets $E\setminus\{a\}$: by 1.2(a), this is exactly $a\in\overline{E\setminus\{a\}}$. Without the hypothesis, $a$ has a neighborhood $U$ with $(U\cap E)\setminus\{a\}=\varnothing$ (for instance, $a$ isolated in $E\cup\{a\}$), and the "filter" contains $\varnothing$: every $L$ would be a limit.

(b) Intervals $(L-\varepsilon,L+\varepsilon)$ form a base of $\mathcal N(L)$, and intervals around $a$ a base of $\mathcal N(a)$. So $f_*\mathcal N^*_E(a)\to L$ says: for every $\varepsilon>0$, $f^{-1}(L-\varepsilon,L+\varepsilon)\in\mathcal N^*_E(a)$, that is, there is $\delta>0$ with $|f(x)-L|<\varepsilon$ whenever $x\in E$ and $0<|x-a|<\delta$. This is the $\varepsilon$–$\delta$ definition. For the right-hand limit, replace $E$ by $E\cap(a,\infty)$ (assuming $a$ is in the closure of that set). For $x\to+\infty$, take $X=[-\infty,+\infty]$ with its order topology, $E\subseteq\mathbb R$ unbounded above and $a=+\infty$: the rays $(M,+\infty]$ with $M\in\mathbb R$ form a neighborhood base at $+\infty$ (1.5(a)), so the condition reads "for every $\varepsilon$ there is $M$ with $|f(x)-L|<\varepsilon$ for $x\in E$, $x>M$". For sequences, $E=\mathbb N$ and $a=+\infty$: the members of $\mathcal N^*_{\mathbb N}(+\infty)$ are the subsets of $\mathbb N$ containing all $n>M$ for some $M$, that is, the cofinite subsets. This is the **Fréchet filter**, the tail filter of the sequence $1,2,3,\dots$, and its pushforward along $n\mapsto x_n$ is the tail filter of $(x_n)$ (6.2(a)). So "$\lim_{n\to\infty}x_n=L$" in the filter sense is $x_n\to L$.

(c) Since pushforward is monotone and $(f\circ g)_*=f_*g_*$ (6.2(a)), the condition gives
$$(f\circ g)_*\mathcal N^*_{\mathbb R}(a)=f_*\bigl(g_*\mathcal N^*_{\mathbb R}(a)\bigr)\supseteq f_*\mathcal N^*_{\mathbb R}(b)\supseteq\mathcal N(L).$$
Concretely, the condition says that for every neighborhood $V$ of $b$ there is $\delta>0$ with $g(x)\in V\setminus\{b\}$ whenever $0<|x-a|<\delta$; given $\lim_{x\to a}g(x)=b$, it is equivalent to "$g(x)\ne b$ for all $x\ne a$ in some interval around $a$". (Taking $V=\mathbb R$ gives that; conversely, shrink the $\delta$ from $g\to b$ to this interval.) Counterexample without it: $g\equiv b$ and $f=\mathbf 1_{\{b\}}$. Then $\lim_{x\to a}g(x)=b$ and $\lim_{y\to b}f(y)=0$, but $f\circ g\equiv1$, so $\lim_{x\to a}f(g(x))=1\ne0$.

(d) Let $\mathcal F$ be a filter on $X$ with a countable base $B_1,B_2,\dots$. Replace $B_n$ by $C_n=B_1\cap\dots\cap B_n$: the $C_n$ lie in $\mathcal F$, decrease, and still form a base (each member of $\mathcal F$ contains some $B_n\supseteq C_n$). If the tail filter $\mathcal T$ of $(x_n)$ refines $\mathcal F$, then $g_*\mathcal T\supseteq g_*\mathcal F$, so $g_*\mathcal F\to L$ implies $g_*\mathcal T\to L$, which is $g(x_n)\to L$ (6.2(a), 6.1(b)); this direction needs no countable base. Conversely, if $g_*\mathcal F\not\to L$, some neighborhood $W$ of $L$ has $g^{-1}(W)\notin\mathcal F$, so no $C_n$ lies inside $g^{-1}(W)$. Choose $x_n\in C_n\setminus g^{-1}(W)$ (*countable choice*). The tail $\{x_m:m\ge n\}$ lies in $C_n$, so $\mathcal T\supseteq\mathcal F$; but $g(x_n)\notin W$ for every $n$.

(e) Let $(U_n)$ be a decreasing neighborhood base at $a$ (4.5(a)). The sets $(U_n\cap E)\setminus\{a\}$ form a countable base of $\mathcal N^*_E(a)$, so (d) applies with $X=E$, $\mathcal F=\mathcal N^*_E(a)$ and $g=f$. A sequence in $E$ has tail filter refining $\mathcal N^*_E(a)$ exactly when it converges to $a$ and is *eventually* in $E\setminus\{a\}$. This is the trap: (d) quantifies over these sequences, while Heine's criterion quantifies over sequences lying *entirely* in $E\setminus\{a\}$. They give the same condition. Every sequence of the second kind is of the first kind. Conversely, if $(x_n)$ converges to $a$ and $x_n\neq a$ for $n\ge N$, replace $x_1,\dots,x_{N-1}$ by $x_N$; the new sequence lies in $E\setminus\{a\}$ and converges to $a$, and its image differs from $(f(x_n))$ in finitely many terms, so the two images have the same tail filter and the same limits. (*Countable choice*, through (d).)

*Connection.* This problem is where the analysis series meets Part II: every limit of real analysis is a filter limit, and the chain rule for limits (c) is functoriality of pushforward plus one inclusion of filters.

**6.4.** *Hint:* Use the sets $A\cap U$, and ask whether any of them can be empty.

*Solution:* (a) If $p\in\overline A$, every $A\cap U$ with $U\in\mathcal N(p)$ is nonempty (1.2(a)), the family is nonempty, and $(A\cap U)\cap(A\cap V)=A\cap(U\cap V)$. So it is a filter base. The filter it generates contains $A=A\cap X$, and contains each $U\supseteq A\cap U$, so it converges to $p$.

(b) If $\mathcal F\ni A$ and $\mathcal F\to p$, then for $U\in\mathcal N(p)$ both $U$ and $A$ lie in $\mathcal F$, so $A\cap U\in\mathcal F$, and it is nonempty because $\varnothing\notin\mathcal F$. Every neighborhood of $p$ meets $A$, so $p\in\overline A$ by 1.2(a).

*Comparison with 4.2.* The filter of (a) is the tail filter of the net of 4.2(b): that net's tail at $(U,a)$ is $A\cap U$. The filter proof needs no index set and no directedness check, because closure under finite intersections is the directedness.

**6.5.** *Hint:* (a) A filter cannot contain disjoint sets. When separation fails, use the intersections of one neighborhood of each point. (c) What is $\mathcal N(p)$ in the cofinite topology?

*Solution:* (a) If $X$ is Hausdorff and $\mathcal F$ converges to $p\neq q$, disjoint open neighborhoods $U\ni p$ and $V\ni q$ both lie in $\mathcal F$, so $\varnothing=U\cap V\in\mathcal F$, which is impossible. Conversely, suppose distinct $p,q$ cannot be separated. Then $U\cap V\ne\varnothing$ for all $U\in\mathcal N(p)$, $V\in\mathcal N(q)$ (their open witnesses meet), and $(U\cap V)\cap(U'\cap V')=(U\cap U')\cap(V\cap V')$. So these sets form a filter base, and the filter they generate contains $\mathcal N(p)$ (each $U\supseteq U\cap X$) and $\mathcal N(q)$: it converges to both. *Nets:* $X$ is Hausdorff exactly when no net converges to two different points. A net with two limits has a tail filter with two limits (6.1(b)); a filter with two limits is the tail filter of a net (5.4) with two limits.

(b) In the indiscrete topology $\mathcal N(p)=\{X\}$, which lies in every filter. So every filter converges to every point (and $X\ne\varnothing$ whenever there are filters).

(c) The space is T1 by 1.6(c). A neighborhood of $p$ contains a nonempty open set, which is cofinite; so $\mathcal N(p)$ consists of the cofinite sets containing $p$. A sequence of distinct points meets each finite set $F$ in at most $|F|$ terms, so it is eventually in $X\setminus F$. Hence it is eventually in every cofinite set, in particular in every neighborhood of every point. (Compare 1.6(a): limits of sequences are unique in Hausdorff spaces; here they are as non-unique as possible.)

**6.6.** *Hint:* A basic neighborhood of $p$ is an intersection of finitely many cylinders, and a filter is closed under finite intersections. In the box topology, look at a singleton.

*Solution:* (a) The projections are continuous, so $\mathcal F\to p$ gives $(\pi_i)_*\mathcal F\to p_i$ by 6.2(b). Conversely, suppose $(\pi_i)_*\mathcal F\to p_i$ for all $i$. A basic neighborhood of $p$ is $\bigcap_{j=1}^n\pi_{i_j}^{-1}(U_j)$ with $U_j$ an open neighborhood of $p_{i_j}$ (2.2(a)). Each $U_j$ lies in $(\pi_{i_j})_*\mathcal F$, that is, $\pi_{i_j}^{-1}(U_j)\in\mathcal F$; so the finite intersection lies in $\mathcal F$ (for $n=0$ it is $X\in\mathcal F$). Every neighborhood of $p$ contains such a set, so $\mathcal N(p)\subseteq\mathcal F$.

(b) A net $(x_d)$ converges to $p$ exactly when $(\pi_i(x_d))\to p_i$ for every $i$: apply (a) to the tail filter, using 6.1(b) and 6.2(a). Directly: for a basic neighborhood with $n$ constrained coordinates, take a common upper bound of the $n$ thresholds.

(c) The finiteness is spent in one step: the intersection $\bigcap_j\pi_{i_j}^{-1}(U_j)$ is finite, and filters are closed only under *finite* intersections (in net language: only finitely many thresholds have a common upper bound). If a basic neighborhood could constrain infinitely many coordinates, membership of each cylinder would not give membership of their intersection.

(d) In the box topology on $\{0,1\}^{\mathbb N}$, every singleton $\{x\}=\prod_n\{x_n\}$ is open, so the box topology is discrete, and a filter converges to $x$ only if it contains $\{x\}$. Take $e^{(k)}=\mathbf 1_{\{k\}}$. For each fixed $n$, $e^{(k)}_n=0$ once $k>n$, so the coordinate pushforwards of its tail filter converge to $0$. But no $e^{(k)}$ equals $0$, so the sequence never enters the box-open set $\{0\}$ and does not converge to $0$ in the box topology. (The companion's example works the same way: $\mathbf 1_{\{1,\dots,n\}}$ converges coordinatewise to $\mathbf 1$ and never enters $\{\mathbf 1\}$.) The forward direction of (a) still holds for the box topology, whose projections are continuous; only the converse fails, at exactly the step of (c).

(e) *(The Hilbert cube.)* By (b) for the directed set $\mathbb N$, a sequence in $Q$ converges to $x$ exactly when each coordinate sequence $(x^{(k)}_n)_k$ converges to $x_n$. For fixed $n$, $e^{(k)}_n=0$ for all $k>n$, so $e^{(k)}\to0$ in $Q$. Yet $\sup_n|e^{(k)}_n|=e^{(k)}_k=1$ for every $k$, so the convergence is not uniform in the coordinates. The set $\prod_n[0,\tfrac12)$ is box-open, since $[0,\tfrac12)=(-1,\tfrac12)\cap[0,1]$ is open in $[0,1]$; it contains $0$ but no $e^{(k)}$, whose $k$th coordinate is $1$. So $(e^{(k)})$ does not converge to $0$ in the box topology on $Q$, the same phenomenon as in (d).

For the neighborhood base, let $V_N=\{y\in Q:|y_n-x_n|<1/N\text{ for all }n\le N\}$. It is a finite intersection of cylinders, so it is open, and it contains $x$. Let $\prod_nU_n$ be a basic neighborhood of $x$, with $U_n=[0,1]$ outside a finite set $F$. For $n\in F$, pick $\varepsilon_n>0$ with $(x_n-\varepsilon_n,x_n+\varepsilon_n)\cap[0,1]\subseteq U_n$ (finitely many choices, so no axiom; or take the least admissible $\varepsilon_n$ of the form $1/m$). Choose $N\ge\max F$ with $1/N\le\min_{n\in F}\varepsilon_n$ (any $N$ if $F=\varnothing$). Then $V_N\subseteq\prod_nU_n$. Both features of $V_N$ are needed: a fixed radius, or a fixed finite set of coordinates, gives no base. So every point of $Q$ has a countable neighborhood base, and by 4.5(b)–(c) sequences detect closure and continuity in $Q$ (with countable choice, through 4.5; part (e) itself uses none). Contrast the uncountable cube $\{0,1\}^I$ of 4.1, where $\mathbf 1$ has no countable base (4.5(e)): the difference is exactly that a countable base must constrain countably many coordinates. Problem 12.1 turns $V_N$ into a metric, and 12.4 proves $Q$ compact in two ways.

**6.7 Three proofs and Core: initial topologies.**

*Hint:* (a) Finite intersections of sets $f_i^{-1}(V)$ form a neighborhood base, as in 6.6. (b) To show that $g$ preserves limits, push forward along each $f_i$. (d) Apply the net form of (a) to $(g(z_e))$.

*Solution of (a) (Export E12, second half; full solution).* Give $X$ the initial topology. Each $f_i$ is continuous, so $\mathcal F\to p$ implies $(f_i)_*\mathcal F\to f_i(p)$ by 6.2(b). Conversely, suppose $(f_i)_*\mathcal F\to f_i(p)$ for every $i$. By 2.1(a) and 1.1(b), the finite intersections $\bigcap_{j=1}^nf_{i_j}^{-1}(V_j)$, with $V_j$ open in $Y_{i_j}$, form a basis, so those containing $p$ form a neighborhood base at $p$; for these, each $V_j$ is an open neighborhood of $f_{i_j}(p)$. The hypothesis gives $V_j\in(f_{i_j})_*\mathcal F$, that is, $f_{i_j}^{-1}(V_j)\in\mathcal F$; the finite intersection lies in $\mathcal F$ (it is $X$ when $n=0$). Every neighborhood of $p$ contains one of these sets, so $\mathcal N(p)\subseteq\mathcal F$, and $\mathcal F\to p$.

*Net form.* Let $\mathcal T$ be the tail filter of $(x_d)$. By 6.1(b), $x_d\to p$ iff $\mathcal T\to p$. By the filter form, this holds iff $(f_i)_*\mathcal T\to f_i(p)$ for every $i$. By 6.2(a), $(f_i)_*\mathcal T$ is the tail filter of $(f_i(x_d))$, so by 6.1(b) again this holds iff $f_i(x_d)\to f_i(p)$ for every $i$. No choice is used. (For sequences this recovers 2.1(e); for $X$ empty the statement is vacuous.)

*Proof (traditional, 2.1(b)):* If $g$ is continuous, so is each composite $f_i\circ g$. Conversely, $g^{-1}\bigl(f_i^{-1}(V)\bigr)=(f_i\circ g)^{-1}(V)$ is open for every subbasic set $f_i^{-1}(V)$, so $g$ is continuous by the subbasis test 1.3(a)(iii). For products this is 2.2(c).

*Proof (filters, (b)):* One direction is composition. Conversely, let every $f_i\circ g$ be continuous, and let $\mathcal H\to z$ in $Z$. Then $(f_i)_*(g_*\mathcal H)=(f_i\circ g)_*\mathcal H\to f_i(g(z))$ for every $i$, by 6.2. By (a), $g_*\mathcal H\to g(z)$. So $g$ preserves filter limits, and it is continuous by 6.2(b) (it is enough to take $\mathcal H=\mathcal N(z)$).

*(c) Special cases.* For a subspace $A\subseteq X$ with inclusion $j$ (2.1(d)), (a) says: a filter $\mathcal F$ on $A$ converges to $p\in A$ in the subspace topology exactly when $j_*\mathcal F=\{B\subseteq X:B\cap A\in\mathcal F\}$ converges to $p$ in $X$; for nets, a net in $A$ converges in $A$ exactly when it converges in $X$. For a product with its projections, (a) is 6.6(a)–(b).

*Proof (nets, (d)):* One direction is composition. Conversely, let every $f_i\circ g$ be continuous, and let $z_e\to z$ in $Z$. By 4.3, $f_i(g(z_e))\to f_i(g(z))$ for every $i$. By the net form of (a), $g(z_e)\to g(z)$. So $g$ preserves net limits, and it is continuous by 4.3. Unwinding the net form of (a) gives the companion's direct version: a basic neighborhood of $g(z)$ is $\bigcap_{j=1}^nf_{i_j}^{-1}(V_j)$; each $f_{i_j}(g(z_e))$ is eventually in $V_j$; a common upper bound of the $n$ thresholds puts $g(z_e)$ in the basic neighborhood.

*Comparison:* The traditional proof is the shortest, because preimages commute with the operations that generate the topology from its subbasis: it checks one preimage. The filter proof says most directly *why* the theorem is true. Continuity is preservation of convergence (6.2(b)), and convergence in an initial topology is tested map by map ((a)); so the universal property is the composite of these two facts, and (a) is the stronger statement (export E12 asks for it separately). The net proof is the filter proof with 4.3 in place of 6.2 and with the bookkeeping of thresholds. All three proofs spend the finiteness of basic sets once: the traditional proof in "a subbasis generates through finite intersections", the filter proof in closure of $\mathcal F$ under finite intersections, the net proof in a common upper bound of finitely many thresholds. None uses choice.

*Connection.* Analysis Book III builds the weak and weak-* topologies as initial topologies and uses (a) to test convergence of nets coordinate by coordinate, for example $x_d\to x$ weakly iff $\varphi(x_d)\to\varphi(x)$ for every continuous linear functional $\varphi$.

**Exit 6.** *Solution:* The tail filter of $0,1,0,1,\dots$ consists of the sets containing $\{0,1\}$. No $p\in\mathbb R$ is a limit: the neighborhood $(p-\tfrac13,p+\tfrac13)$ cannot contain both $0$ and $1$. The subsequences of odd and of even terms are constant, with tail filters the principal filters of $\{0\}$ and of $\{1\}$. Both contain the tail filter, so they refine it, and they converge to $0$ and to $1$. As in 3.6(c), where a sequence with no limit still had convergent subsequences, the failure to converge is repaired by refining; Chapter 7 calls $0$ and $1$ cluster points, and 7.1(c) shows that cluster points are exactly the limits of refinements.
