# *Topology Through Problems I*: Hints and Condensed Solutions, batch S4 (Chapters 9–10)

*Batch S4 of the solutions file, for concatenation at final assembly. It covers Chapter 9 (Sections 9A and 9B) and Chapter 10 (Sections 10A and 10B). The entries adapt the author's* Nets and Filters *companion (v2): NF 6.1–6.11 → 9.1–9.11, NF 7.1–7.5 → 10.1–10.5, NF E.1–E.3 → 10.6–10.8, with every internal reference renumbered by the Part II map (NF 0.2(a)–(c) → 3.4(a), NF 0.2(d) → 3.4(b), NF 0.1(c) → 2.1(b) or 2.2(c), NF Part $p$ → Chapter $p+3$). Where Part I now gives the traditional proof, the entry points to it. Entries were added or extended for the new lettered parts (9.3(a)–(c), 9.7(a)–(b), 10.2(a)–(c), 10.6(a)–(b), 10.7(a)–(b), 10.8(a)–(c)), for the comparisons the house format asks for, and for the two Exits. Some entries depend on errata recorded in* `Topology-Through-Problems-I-Errata-S4-v1.md`*; they are marked. Both errata (S4-1, S4-2) have been applied to the part file by the Parts I–II errata session, so the book text now carries the Background step and the choice tags that these entries use.*

*Coverage: every ★★ and ★★★ problem of Chapters 9–10, the Four proofs problems 9.1–9.4 (9.1 is ★), the Two proofs problem 9.8 and the two-proof parts of 9.9, and short notes on the ★ problems 9.6, 10.1, 10.6 (which carries the completed dictionary promised in "Why nets and filters") and on Exits 9 and 10. There are no prerequisite problems in these chapters.*

## Chapter 9

### 9A. Products of compact spaces

**9.1 Four proofs (I): the tube lemma.**

*Hint:* For (c), write down what the inductive step would have to be at an infinite stage, and ask where the induction would end.

*Solution:* (a) This is 3.5(b). Let $\mathcal W$ be an open cover of $X\times K$. For $x\in X$ the slice $\{x\}\times K$ is homeomorphic to $K$, so finitely many members of $\mathcal W$ cover it, and the tube lemma (3.5(a)) gives an open $U\ni x$ with $U\times K$ inside their union. So the open sets $U$ for which $U\times K$ is covered by finitely many members of $\mathcal W$ cover $X$; finitely many of them cover $X$, and the corresponding finitely many finite families cover $X\times K$. Taking *all* such $U$, rather than one $U_x$ for each $x$, means that no choice is made. (b) $X_1\times\cdots\times X_n\cong(X_1\times\cdots\times X_{n-1})\times X_n$, by the universal property of products (2.2(c)) in both directions; induct on $n$.

(c) The induction proves the statement for each finite $n$, but an infinite product is not $X_1\times\cdots\times X_n$ for any $n$. The natural attempt for a countable product, $\prod_{n\ge1}X_n\cong X_1\times\prod_{n\ge2}X_n$, needs the compactness of the second factor, which is the statement being proved: the recursion never reaches a base case. Iterating the tube lemma along the coordinates produces infinitely many tube conditions, one per coordinate, and the intersection of infinitely many open sets need not be open; this is exactly the finiteness of basic open sets (2.2(a)) that the argument cannot get around. Knowing that every finite subproduct is compact does not by itself give the compactness of the whole product. What is missing is one argument that controls all the finite subproducts at once: a maximal object, as in 9.2 (a maximal bad cover) and 9.3 (an ultrafilter). For countable products of metric spaces there is a second way out, a diagonal argument with sequences, which Chapter 12 uses for the Hilbert cube (12.4).

*Comparison:* This proof uses no choice and no maximality principle, and it stops at finite products. The full comparison is in 9.4(b).

**9.2 Four proofs (II): Alexander's subbase lemma.**

*Hint:* (a) If $\mathcal M$ is a maximal open cover with no finite subcover and $U\notin\mathcal M$ is open, then $\mathcal M\cup\{U\}$ has a finite subcover, so $U$ together with finitely many members of $\mathcal M$ covers $X$. Apply this to the subbasic sets $S_1,\dots,S_n$ whose intersection is a basic neighborhood of a point. (b) If, in every coordinate, the cylinders of the cover fail to cover the factor, pick an uncovered point in each coordinate.

*Solution:* (a) Suppose $X$ is not compact. Let $P$ be the set of open covers of $X$ with no finite subcover, ordered by inclusion; it is nonempty. The union of a nonempty chain in $P$ is an open cover, and it has no finite subcover, because a finite subfamily of the union lies in a single member of the chain. Every element of $P$ bounds the empty chain. Zorn's lemma gives a maximal $\mathcal M\in P$. For each open $U\notin\mathcal M$, the family $\mathcal M\cup\{U\}$ is an open cover strictly larger than $\mathcal M$, so it has a finite subcover, which must contain $U$; hence $U\cup A_U=X$ for some finite union $A_U$ of members of $\mathcal M$.

Now let $x\in X$. Pick $W\in\mathcal M$ containing $x$, and subbasic $S_1,\dots,S_n$ with $x\in S_1\cap\dots\cap S_n\subseteq W$ (the finite intersections of $\mathcal S$ form a basis, 1.1(b)). If $n=0$, then $W=X$ and $\{W\}$ is a finite subcover, which is impossible. If no $S_j$ were in $\mathcal M$, then $W\cup A_{S_1}\cup\dots\cup A_{S_n}=X$: a point outside every $A_{S_j}$ lies in every $S_j$, hence in $W$. That is a finite subcover from $\mathcal M$, which is impossible. So some $S_j$ containing $x$ lies in $\mathcal M$. Hence $\mathcal M\cap\mathcal S$ covers $X$; by hypothesis it has a finite subcover, which is a finite subcover from $\mathcal M$: a contradiction. Only finitely many sets $A_{S_j}$ are picked for the given $x$, and the covering of $X$ by $\mathcal M\cap\mathcal S$ is an existence statement for each point, so the only choice in (a) is Zorn's lemma.

(b) The cylinders $\pi_i^{-1}(U)$ form a subbasis of the product topology (Chapter 2 Definitions). If some factor is empty, the product is empty and compact; if $I=\varnothing$, the product is a point. Otherwise let $\mathcal C$ be a cover of $\prod_iX_i$ by cylinders, and let $\mathcal U_i$ be the family of open $U\subseteq X_i$ with $\pi_i^{-1}(U)\in\mathcal C$. If some $\mathcal U_i$ covers $X_i$, finitely many of its members do, since $X_i$ is compact, and their cylinders cover the product. Otherwise choose, for each $i$, a point $x_i\in X_i$ covered by no member of $\mathcal U_i$. Then $(x_i)_i$ lies in no member of $\mathcal C$, a contradiction. So every cover by subbasic sets has a finite subcover, and (a) applies.

(c) Zorn's lemma in (a), on the poset of bad covers. A choice function in (b): one uncovered point $x_i$ in each factor. Nothing else is chosen. Some use of the full axiom of choice is unavoidable somewhere in any proof of the general theorem, since by 9.5 Tychonoff's theorem implies the axiom of choice; here it is the choice function in (b).

*Comparison:* The maximal object is a cover, and the Zorn argument is entangled with the topology (it uses the subbasis inside the maximality step). The finiteness used is that basic sets are *finite* intersections of cylinders: the step "if no $S_j$ is in $\mathcal M$" needs $n$ finite. See 9.4(b).

**9.3 Core and Four proofs (III): ultrafilters.** *(Export E11; full solution.)*

*Hint:* Fix the ultrafilter on the product before selecting any coordinate limits. Then the product convergence criterion 6.6(a) does all the work.

*Solution:* **Theorem.** Every product $\prod_{i\in I}X_i$ of compact spaces is compact.

(a) Suppose first that every $X_i$ is nonempty and $I\ne\varnothing$ (the other cases are (b)). By 8.5 it suffices to show that every ultrafilter $\mathcal U$ on $X=\prod_iX_i$ converges. Fix such a $\mathcal U$. For each $i$, the pushforward $(\pi_i)_*\mathcal U$ is a filter on $X_i$ (6.2(a)) and an ultrafilter (8.2(a)). Since $X_i$ is compact, it converges: by 7.4(iii) it has a cluster point, and by 8.2(c) a cluster point of an ultrafilter is a limit. (This is the direction of 8.5 that uses no choice.) Choose one limit $p_i$ of $(\pi_i)_*\mathcal U$ for each $i$, and put $p=(p_i)_i$. Then $(\pi_i)_*\mathcal U\to p_i$ for every $i$, so $\mathcal U\to p$ by 6.6(a). Every ultrafilter on $X$ converges, so $X$ is compact by 8.5, in the direction that extends a filter to an ultrafilter (8.3). *(Choice: Zorn, through 8.5 and 8.3; and a choice function, the coordinate limits $p_i$.)*

(b) If $I=\varnothing$, the product is the one-point space (the empty family), which is compact. If some $X_j$ is empty, the product is the empty space, which is compact (the empty subfamily of any open cover already covers it). There are no filters at all on the empty set (a filter on $\varnothing$ would contain $X=\varnothing$), so the criterion of 8.5 holds vacuously there too, and the argument of (a) also goes through verbatim; the cases are listed only to make sure that nothing in (a) silently assumed a point.

(c) If every $X_i$ is Hausdorff, each $(\pi_i)_*\mathcal U$ has exactly one limit (6.5(a)), so $p$ is determined by $\mathcal U$ and no choice function is needed: $p_i$ is "the" limit. The ultrafilter lemma is still used, inside 8.5. This is why Tychonoff's theorem for compact Hausdorff spaces needs only the ultrafilter lemma (and is used in that form in 9.8(c), 12.4 and 15.2), whereas the general theorem implies the full axiom of choice (9.5).

*Comparison:* The same shape as 9.2: a maximal object, then the coordinates one at a time. But the maximality was proved once and for all in 8.3, in a form that never mentions topology, and its topological consequence was packaged as 8.5; what remains is three lines. The finiteness of basic neighborhoods is used inside 6.6(a) (a filter is closed under *finite* intersections). See 9.4(b).

**9.4 Four proofs (IV): universal nets.**

*Hint:* (a) Push the tail filter of a universal subnet to each coordinate. (b) Line the proofs up step by step: maximal object, then coordinates, then finiteness.

*Solution:* (a) Let $(x_d)$ be a net in $\prod_iX_i$. By 8.6(a) it has a universal subnet $(y_e)$. For each $i$, the tail filter of the coordinate net $(\pi_i(y_e))$ is the pushforward along $\pi_i$ of the tail filter of $(y_e)$ (6.2(a)); that tail filter is an ultrafilter (8.2(b)), so its pushforward is an ultrafilter (8.2(a)), and $(\pi_i(y_e))$ is universal (8.2(b)). In the compact space $X_i$ a universal net converges (8.6(b), the direction through 7.4 and 8.2(c)). Choose a limit $p_i$ for each $i$. By the net form of 6.6 (6.6(b)), $(y_e)\to(p_i)_i$. So every net in the product has a convergent subnet, and the product is compact by 7.4(iv). Ultrafilters entered through 8.6(a), which rests on 8.3 (the ultrafilter lemma) and 7.3 (realizing the ultrafilter as the tail filter of a subnet), and again in 8.2, which turns "universal" into "ultrafilter tail". Empty products are as in 9.3(b).

(b) The four proofs:

| Proof | Maximality principle | Coordinates chosen | Finiteness used |
|---|---|---|---|
| 9.1, tube lemma (3.5(b)) | none | none | the product itself is finite; only finitely many tubes are intersected |
| 9.2, Alexander | Zorn, on covers with no finite subcover | the uncovered points $x_i$ | basic sets are finite intersections of cylinders (the step with $S_1,\dots,S_n$) |
| 9.3, ultrafilters | ultrafilter lemma (8.3), inside 8.5 | the limits $p_i$ (none if the factors are Hausdorff, 9.3(c)) | 6.6(a): filters are closed under finite intersections |
| 9.4, universal nets | ultrafilter lemma, through 8.6 (8.3 and 7.3) | the limits $p_i$ | 6.6, for nets |

Proofs 9.2 and 9.3 have the same shape: take a maximal object, then handle the coordinates one at a time. In 9.2 the maximal object is a cover, and the Zorn argument is intertwined with the subbasis. In 9.3 the maximality was proved once, in 8.3, for filters on an arbitrary set, and its topological meaning was packaged as 8.5. That is the sense in which 9.3 is "Alexander's lemma with the Zorn step moved into 8.3": the hard part of 9.2(a), finding a maximal object and exploiting its maximality, becomes the ultrafilter lemma plus the dichotomy (8.1), and what is left (9.3(a)) is the analogue of 9.2(b). Proof 9.4 adds a layer on top of 9.3: its maximal object is an ultrafilter disguised as a subnet, and it reaches the ultrafilter through 7.3. Proof 9.1 needs no maximal object because it never meets an infinite product. Every proof uses the finiteness of the product basis somewhere; in 9.1 it is the reason the proof stops.

*Comparison:* Proof 9.3 is the shortest once Chapter 8 is in place, and it is the one exported (E11). Proof 9.4 is 9.3 with indices added; the subnet buys nothing here (compare the remark in 10.7(b) that a subnet never made a proof shorter). Proof 9.2 is the only one that stays inside open covers, and the price is that the maximality argument has to be redone with the topology attached.

**9.5 Extension: Tychonoff implies choice.**

*Hint:* A space with finitely many open sets is compact. Finitely many choices need no axiom.

*Solution:* (a) The open sets $\varnothing$, $\{\star_i\}$, $Y_i$ form a topology (they are closed under unions and intersections). Any open cover has at most three distinct members, so it is a finite subcover of itself: $Y_i$ is compact. $X_i=Y_i\setminus\{\star_i\}$ is closed. The point $(\star_i)_{i\in I}$ is defined by one rule for all $i$, so $\prod_iY_i\ne\varnothing$ without choice. With $\star_i=X_i$, the axiom of foundation gives $X_i\notin X_i$, so $\star_i\notin X_i$, and the whole family $(Y_i)$ is defined without choice.

(b) Each $\pi_i^{-1}(X_i)$ is closed, since $\pi_i$ is continuous. For a finite $F\subseteq I$, choose $x_i\in X_i$ for $i\in F$; this is finitely many choices from nonempty sets, which ZF proves by induction on $|F|$. The point equal to $x_i$ on $F$ and to $\star_j$ for $j\notin F$ lies in $\bigcap_{i\in F}\pi_i^{-1}(X_i)$. For $F=\varnothing$ the intersection is $\prod_iY_i$, nonempty by (a). So the family has FIP. By the assumed Tychonoff theorem, $\prod_iY_i$ is compact, and 7.4 (i)⇒(ii) (complements, no choice) gives a point in $\bigcap_i\pi_i^{-1}(X_i)=\prod_iX_i$. So every product of nonempty sets is nonempty: the axiom of choice.

*Remark:* The spaces $Y_i$ are not T1 (the point $\star_i$ lies in every nonempty open set). This is essential: Tychonoff's theorem for *Hausdorff* spaces follows from the ultrafilter lemma alone (9.3(c)), which is known to be strictly weaker than the axiom of choice. The coordinate choice that 9.3(c) removes for Hausdorff factors is exactly the choice that Kelley's non-Hausdorff spaces force back in.

### 9B. Ultrafilters as points

**9.6.** *(★; note.)* The identities in (a) are the filter axioms and the dichotomy (8.1(a)) read through hats. For (b), the hats cover ($\widehat D=\beta D$) and are closed under intersection, so they form a basis (1.1(a)); each is clopen because its complement is the hat $\widehat{D\setminus A}$; and $\mathcal U\ne\mathcal V$ disagree on some $A$, so $\widehat A$ and $\widehat{D\setminus A}$ separate them. For (c), $\widehat{\{d\}}=\{\iota(d)\}$ by 8.1(b), so $\iota$ is injective with discrete image and is an embedding, and a nonempty hat $\widehat A$ has $A\ne\varnothing$ and contains $\iota(a)$ for any $a\in A$, so the image is dense.

**9.7 Core: an ultrafilter of ultrafilters.**

*Hint:* Use all the identities of 9.6(a). Then test convergence only on the hats containing $\mathcal U$.

*Solution:* (a) $D\in\mathcal U$ because $\widehat D=\beta D\in\mathcal W$, and $\varnothing\notin\mathcal U$ because $\widehat\varnothing=\varnothing\notin\mathcal W$. If $A\subseteq B$ then $\widehat A\subseteq\widehat B$, so $\mathcal U$ is upward closed; $\widehat{A\cap B}=\widehat A\cap\widehat B$, so $\mathcal U$ is closed under intersections. So $\mathcal U$ is a filter. Since $\widehat{D\setminus A}=\beta D\setminus\widehat A$ and $\mathcal W$ contains exactly one of $\widehat A$ and its complement (8.1(a)), $\mathcal U$ contains exactly one of $A$ and $D\setminus A$, so it is an ultrafilter (8.1(a)). For convergence: every neighborhood of $\mathcal U$ contains a basic open $\widehat A\ni\mathcal U$, that is, one with $A\in\mathcal U$, that is, with $\widehat A\in\mathcal W$. So $\mathcal W$ contains every neighborhood of $\mathcal U$: $\mathcal W\to\mathcal U$.

(b) Every ultrafilter on $\beta D$ converges, so $\beta D$ is compact by 8.5, in the direction that uses the ultrafilter lemma. No product theorem was used, only the explicit basis of hats. *(Choice: Zorn, through 8.5.)* The proof also identifies the limit explicitly: an ultrafilter of ultrafilters converges to the ultrafilter of sets whose hats it contains. (Compare the monad structure of the ultrafilter construction in *Category Theory Through Problems* 12.13, where this $\mathcal U$ is the multiplication applied to $\mathcal W$.)

**9.8 Two proofs: $\beta D$ inside a cube.**

*Hint:* (a) The cylinders $\{\chi:\chi(A)=1\}$ and $\{\chi:\chi(A)=0\}$ pull back to hats. (b) Each condition involves at most three coordinates.

*Solution:* (a) An ultrafilter is determined by its members, so $\mathcal U\mapsto\chi_{\mathcal U}$ is injective. The subbasic open sets of $\{0,1\}^{\mathcal P(D)}$ are the cylinders $\{\chi(A)=1\}$ and $\{\chi(A)=0\}$, whose preimages are $\widehat A$ and $\widehat{D\setminus A}$; so the map is continuous (1.3(a)(iii)). It sends the basic open set $\widehat A$ onto the image intersected with the cylinder $\{\chi(A)=1\}$, so it is open onto its image, and it is an embedding.

(b) Each $\chi_{\mathcal U}$ satisfies the three conditions: $D\in\mathcal U$; $A\cap B\in\mathcal U$ exactly when $A,B\in\mathcal U$; and the dichotomy. Conversely, let $\chi$ satisfy them and put $\mathcal U=\{A:\chi(A)=1\}$. It contains $D$. It omits $\varnothing$, because $\chi(\varnothing)=\chi(D\setminus D)=1-\chi(D)=0$. It is closed under intersection. It is upward closed: if $A\subseteq B$, then $\chi(A)=\chi(A\cap B)=\chi(A)\chi(B)$, so $\chi(A)=1$ forces $\chi(B)=1$. It satisfies the dichotomy, so it is an ultrafilter (8.1(a)) with $\chi_{\mathcal U}=\chi$. Each condition, for fixed $A,B$, says that the projection of $\chi$ onto at most three coordinates (a continuous map into the finite discrete space $\{0,1\}^3$) lands in a given subset, which is closed. The image is the intersection of all these closed sets, so it is closed. (For $D=\varnothing$ the conditions are contradictory, the image is empty, and $\beta\varnothing=\varnothing$.)

(c) *Proof by the cube:* The cube is compact by Tychonoff's theorem (9.3); its factors $\{0,1\}$ are Hausdorff, so by 9.3(c) no coordinate limits are chosen, and the only choice is the ultrafilter lemma inside 9.3. A closed subset of a compact space is compact (3.4(a)), and $\beta D$ is homeomorphic to the image by (a). *(Choice: Zorn, through 9.3.)*

*Proof by ultrafilters (9.7):* An ultrafilter $\mathcal W$ on $\beta D$ converges to $\mathcal U=\{A:\widehat A\in\mathcal W\}$, and 8.5 gives compactness.

*Comparison:* Both proofs use the ultrafilter lemma exactly once (inside 8.5, through 9.3 or directly) and no other choice. The proof of 9.7 is shorter, names the limit explicitly, and uses no product theorem. The cube proof is longer but more general in spirit: it exhibits $\beta D$ as a closed subspace of a cube, which is the construction that generalizes to every Tychonoff space in Chapter 15 (15.2(a), with the cube of 11.7(b)), and 15.3 identifies the two constructions of $\beta D$ by uniqueness. The cube is the space of 4.1 with $I=\mathcal P(D)$; for infinite $D$ the index set is uncountable, so sequences do not describe its topology, and 9.10 shows that they do not describe $\beta\mathbb N$ either. Compare also *Category Theory Through Problems* 12.15, which proves the same Stone–Čech statement for a set in two ways.

**9.9 Core: the extension property.**

*Hint:* If a convergent filter contains $O$, its limit lies in $\overline O$. Arrange $\overline O\subseteq V$ before taking the hat of $f^{-1}(O)$. For (e), the principal ultrafilters are dense, so use 4.2.

*Solution:* (a) $f_*\mathcal U$ is an ultrafilter (8.2(a)) on the compact space $K$, so it has a cluster point (7.4(iii)), which is a limit (8.2(c)); the limit is unique because $K$ is Hausdorff (6.5(a)). No choice is used.

(b) Let $y=\bar f(\mathcal U)$ and let $V\ni y$ be open. By 3.4(b) there is an open $O$ with $y\in O\subseteq\overline O\subseteq V$. Then $O\in f_*\mathcal U$, so $f^{-1}(O)\in\mathcal U$ and $\mathcal U\in\widehat{f^{-1}(O)}$. For any $\mathcal V$ in this hat, $O\in f_*\mathcal V$, and a filter containing $O$ converges only to points of $\overline O$ (6.4(b)); so $\bar f(\mathcal V)\in\overline O\subseteq V$. The open hat $\widehat{f^{-1}(O)}$ is a neighborhood of $\mathcal U$ mapped into $V$, so $\bar f$ is continuous at $\mathcal U$.

(c) The pushforward of the principal ultrafilter at $d$ is the principal ultrafilter at $f(d)$, which converges to $f(d)$; so $\bar f\circ\iota=f$. Uniqueness: let $g,h:\beta D\to K$ be continuous with $g\circ\iota=h\circ\iota=f$. The set $\{\mathcal U:g(\mathcal U)=h(\mathcal U)\}$ is closed, by 2.2(c) and the closed diagonal of the Hausdorff space $K$ (1.6(d)); it contains the dense set $\iota(D)$ (9.6(c)), so it is all of $\beta D$. Equivalently: if $g(\mathcal U)\ne h(\mathcal U)$, disjoint open neighborhoods $V_1,V_2$ of the two values give a nonempty open set $g^{-1}(V_1)\cap h^{-1}(V_2)$ on which $g\ne h$, and it meets $\iota(D)$, where $g=h$.

(d) $\beta D$ is compact (9.7) and Hausdorff (9.6(b)), $\iota$ is continuous because $D$ is discrete, and every map out of a discrete space is continuous, so (a)–(c) give exactly the universal property of the 9B Definitions. All cases, including $D=\varnothing$, are covered. *(Choice: Zorn, through 9.7; see erratum S4-2.)*

(e) The image of $\iota$ is dense (9.6(c)), so by 4.2 every $\mathcal U\in\beta D$ is the limit of a net $(\iota(d_k))_k$ of principal ultrafilters; the net of 4.2(b), indexed by pairs (open neighborhood, point of $\iota(D)$ in it), needs no choice. If $g$ and $h$ are continuous extensions of $f$, then by 4.3 both $g(\mathcal U)$ and $h(\mathcal U)$ are limits of the net $(f(d_k))_k$, so they are equal by 6.5(a).

*Comparison of (c) and (e):* (e) is the analyst's argument, "two continuous functions that agree on a dense set agree everywhere", and it is as short as (c). The traditional argument (c) uses the Hausdorff property through disjoint neighborhoods (or a closed diagonal); the net argument (e) uses it through unique limits (6.5). Neither needs choice. The filter version is the same as (e) with the filter of 6.4(a) in place of the net. Chapter 15 reuses (c) for Tychonoff spaces (15.2(c)).

**9.10 Transfer: compact but not sequentially compact.**

*Hint:* (a) Let $A$ be the set of indices in the even-numbered positions of the subsequence, and consider the clopen set $\widehat A$. (b) What does the open set $\{e_m\}$ force on a subnet?

*Solution:* (a) Let $(e_{n_k})_k$ be a subsequence, $n_1<n_2<\cdots$, and let $A=\{n_{2k}:k\in\mathbb N\}$. Then $e_{n_{2k}}\in\widehat A$, and $e_{n_{2k+1}}\notin\widehat A$ because $n_{2k+1}\notin A$ (the $n_k$ are distinct). A limit would lie in the open set $\widehat A$ or in the open set $\widehat{\mathbb N\setminus A}$, and the subsequence would be eventually in it; but each of the two sets misses infinitely many terms.

(b) $\beta\mathbb N$ is compact (9.7), so by 7.4(iv) the sequence has a convergent subnet $(e_{\phi(j)})_{j\in J}$. If its limit were $e_m$, the open set $\widehat{\{m\}}=\{e_m\}$ would force $\phi(j)=m$ for all $j$ beyond some $j_0$; but the subnet condition gives $\phi(j)\ge m+1$ for all $j$ beyond some $j_1$, and a common upper bound of $j_0,j_1$ gives a contradiction. So the limit is a nonprincipal ultrafilter. Concretely, every nonprincipal $\mathcal U$ is such a limit. The pushforward $\iota_*\mathcal U$ is an ultrafilter on $\beta\mathbb N$ (8.2(a)), and since $\iota^{-1}(\widehat A)=A$, 9.7(a) shows that it converges to $\{A:\widehat A\in\iota_*\mathcal U\}=\{A:A\in\mathcal U\}=\mathcal U$. It refines the tail filter of $(e_n)$: the tail from $N$ on is $\iota(\{N,N+1,\dots\})$, and $\{N,N+1,\dots\}\in\mathcal U$ because a nonprincipal ultrafilter contains every cofinite set. By 7.3(c), some subnet of $(e_n)$ has tail filter $\iota_*\mathcal U$, and it converges to $\mathcal U$. With 7.8 this shows that compactness and sequential compactness are independent: $[0,\omega_1)$ has the second and not the first, $\beta\mathbb N$ the first and not the second. *(Choice: Zorn, through 9.7.)* Chapter 15 returns to this (15.5(b), (d)).

**9.11 Transfer: ultralimits as extensions.**

*Hint:* (a) Both sides are limits of the same filter $x_*\mathcal U$. (b) A continuous real function on a compact space is bounded. Use uniqueness in 9.9(c).

*Solution:* (a) Apply 9.9 with $D=\mathbb N$ and $K=[-M,M]$: $\bar x(\mathcal U)$ is the limit in $[-M,M]$ of $x_*\mathcal U$. By 8.8, $\lim_{\mathcal U}x_n$ is the limit in $\mathbb R$ of the pushforward of $\mathcal U$ along $x$ viewed as a map into $\mathbb R$. These agree: $[-M,M]$ has the subspace topology, which is the initial topology for the inclusion (2.1(d)), so by 6.7(a) a filter on $[-M,M]$ converges to $L$ there exactly when its pushforward to $\mathbb R$ converges to $L$. For principal $\mathcal U=e_m$ the same formula reads $\bar x(e_m)=x_m$. In particular $\bar x$, viewed as a real function, does not depend on the bound $M$.

(b) *(Harder.)* For a bounded sequence $x$ take $M=\sup_n|x_n|$, so that $\bar x:\beta\mathbb N\to[-M,M]\subseteq\mathbb R$ is a continuous real function. Injective: $\bar x\circ\iota=x$ recovers $x$. Surjective: let $h:\beta\mathbb N\to\mathbb R$ be continuous. Since $\beta\mathbb N$ is compact (9.7), $h(\beta\mathbb N)$ is compact (3.4(a)), hence bounded, say in $[-M,M]$. Then $x=h\circ\iota$ is a bounded sequence, and $h$ and $\bar x$ are continuous maps $\beta\mathbb N\to[-M,M]$ extending $x$, so $h=\bar x$ by uniqueness (9.9(c)). Sums and products: $\bar x+\bar y$ and $\bar x\bar y$ are continuous maps into compact intervals that extend $x+y$ and $xy$, so by uniqueness they are $\overline{x+y}$ and $\overline{xy}$. So $x\mapsto\bar x$ is a ring isomorphism $\ell^\infty\cong C(\beta\mathbb N)$, which is export E14's second half, proved for general $X$ in 15.4. By (a) this also re-proves 8.8(c): linearity and multiplicativity of $\lim_{\mathcal U}$ are those of evaluation at the point $\mathcal U$. *(Choice: Zorn, through 9.7, for the surjectivity; see erratum S4-2.)*

**Exit 9.** *(★; note.)* Encoding what nets eventually do: 5.1 (the tail filter; 5.4 shows every filter arises). Characterizing compactness: 7.4(iii) (every filter has a cluster point), sharpened to limits of ultrafilters in 8.5. Constructing the points of a compact space: 9.6 (the space $\beta D$ of ultrafilters). Chapter 10 adds a fourth role: filters carry structure that topology does not see, Cauchy completeness (10.1–10.2) and convergences that no topology produces (10.4–10.5); Chapter 16 takes the first of these to uniform spaces, and Chapter 15 returns to the third.

## Chapter 10

### 10A. Cauchy filters, Riemann sums, and convergence spaces

**10.1.** *(★; note.)* (a) A Cauchy net for $\varepsilon/2$ has a tail of diameter at most $\varepsilon/2<\varepsilon$; conversely a member of diameter $<\varepsilon$ contains a tail $T_{d_0}$, and indices beyond $d_0$ have values in it. (b) $B(p,\varepsilon/3)$ is in a filter converging to $p$ and has diameter at most $2\varepsilon/3<\varepsilon$. (c) Take $B$ in the filter with diameter $<\varepsilon/2$. Since $p$ is a cluster point, $B(p,\varepsilon/2)$ meets $B$ in some $q$, and then $B\subseteq B(p,\varepsilon)$ by the triangle inequality, so $B(p,\varepsilon)$ is in the filter.

**10.2 Core: completeness.**

*Hint:* (a) A sequence is a net, and a net converges exactly when its tail filter does. (b) Pick a point from the intersection of the first $n$ small sets.

*Solution:* (a) If Cauchy filters converge and $(x_d)$ is a Cauchy net, its tail filter is Cauchy (10.1(a)), so it converges, and then the net converges (6.1(b)). A Cauchy sequence is a Cauchy net, so if Cauchy nets converge, so do Cauchy sequences.

(b) Suppose Cauchy sequences converge, and let $\mathcal F$ be a Cauchy filter. Choose $B_n\in\mathcal F$ of diameter $<1/n$, and put $C_n=B_1\cap\dots\cap B_n\in\mathcal F$; the $C_n$ are nonempty, decreasing and of diameter $<1/n$. Choose $x_n\in C_n$. For $m,n\ge N$ both $x_m$ and $x_n$ lie in $C_N$, so $\rho(x_m,x_n)<1/N$: the sequence is Cauchy, with some limit $p$. Given $B\in\mathcal F$ and $\varepsilon>0$, choose $N$ with $1/N<\varepsilon/2$ and $\rho(x_N,p)<\varepsilon/2$, and pick $y\in B\cap C_N$ (nonempty, since $\mathcal F$ is a filter). Then $\rho(y,p)\le\rho(y,x_N)+\rho(x_N,p)<\varepsilon$. So every ball around $p$ meets every member of $\mathcal F$: $p$ is a cluster point, and $\mathcal F\to p$ by 10.1(c).

(c) Only (b) uses choice: the sequence $(B_n)$ and then the sequence $(x_n)$ are each chosen at once, by countable choice. *(Choice: countable.)* The directions in (a) choose nothing. In $\mathbb R$ the choice can be avoided altogether: a Cauchy net is eventually bounded, and $\inf_{d\ge d_0}\sup T_d$ (the lim sup of 7.10(c)) is its limit, by the argument of 7.10(c) combined with 10.1(c). Chapter 16 (16.3) extends this problem from metric spaces to uniform spaces, with Exit 10's $\varepsilon$-small sets in place of diameters.

**10.3 Transfer: Riemann sums as a net.**

*Hint:* (b) Use uniform continuity, and compare every refinement with one fixed fine partition.

*Solution:* (Throughout $a<b$.) (a) The preorder is reflexive and transitive. Any tagged partition exists (take the left endpoints as tags), so the index set is nonempty. For $P$ and $Q$, the union of their points, with any tags (left endpoints, say), is an upper bound. The preorder is not antisymmetric: the partition $a<b$ with tag $a$ and the same partition with tag $b$ lie above each other but are different.

(b) By uniform continuity (3.6(b)) choose $\delta>0$ with $|f(s)-f(s')|<\varepsilon$ whenever $|s-s'|<\delta$. Fix $P_0$ with mesh $<\delta$, with points $t_k$ and tags $s_k$. If $Q\ge P_0$, each cell $[t_{k-1},t_k]$ of $P_0$ is a union of cells $J$ of $Q$, and the tag $u_J$ of each such $J$ lies in $[t_{k-1},t_k]$, so $|u_J-s_k|<\delta$. Hence
$$|S(Q)-S(P_0)|=\Bigl|\sum_k\sum_{J\subseteq[t_{k-1},t_k]}\bigl(f(u_J)-f(s_k)\bigr)|J|\Bigr|\le\varepsilon(b-a),$$
and any $Q,Q'\ge P_0$ have $|S(Q)-S(Q')|\le2\varepsilon(b-a)$. So the net is Cauchy. $\mathbb R$ is complete, so by 10.2 the net converges. *(Choice: countable, through 10.2(b); see erratum S4-2. The remark in 10.2(c) shows that for $\mathbb R$ it can be avoided.)*

(c) $\le'$ is a total preorder on a nonempty set, hence directed (it is not antisymmetric either). Let $I$ be the limit from (b), and let $\delta$ be as in (b). If $\operatorname{mesh}(Q)<\delta$, the estimate of (b) with $Q$ in place of $P_0$ gives $|S(R)-S(Q)|\le\varepsilon(b-a)$ for every $R\ge Q$. Choose $P_1$ with $|S(R)-I|<\varepsilon$ for all $R\ge P_1$, and take $R$ to be the union of the points of $Q$ and $P_1$, so that $R\ge Q$ and $R\ge P_1$. Then $|S(Q)-I|\le\varepsilon(b-a)+\varepsilon$. Fix any $Q_0$ with mesh $<\delta$ (a uniform partition); every $Q\ge'Q_0$ has mesh $\le\operatorname{mesh}(Q_0)<\delta$, so $|S(Q)-I|\le\varepsilon(b-a+1)$. Hence the mesh net converges to $I$. The two nets have the same index set and different directions; (c) is Riemann's own definition of the integral, and (b) is the refinement (Darboux–Moore–Smith) form. Analysis Book I develops the integral from these definitions.

**10.4 Core: from convergence to topology.**

*Hint:* (c) Use 6.1: a topology is determined by its neighborhood filters, and $\mathcal N(p)$ is the least filter converging to $p$.

*Solution:* (a) In a topological space, the principal ultrafilter at $p$ contains every set containing $p$, in particular every neighborhood: (i). A refinement of a filter containing $\mathcal N(p)$ contains $\mathcal N(p)$: (ii). The intersection $\mathcal F\cap\mathcal G$ of two filters is a filter (each axiom is checked in both), and it contains $\mathcal N(p)$ when both do: (iii).

(b) $\varnothing$ is open vacuously, and $X$ lies in every filter. If $\mathcal F\to p$ with $p\in\bigcup_\alpha U_\alpha$, say $p\in U_\beta$, then $U_\beta\in\mathcal F$, so $\bigcup_\alpha U_\alpha\in\mathcal F$ by upward closure. If $\mathcal F\to p$ with $p\in U\cap V$, then $U,V\in\mathcal F$, so $U\cap V\in\mathcal F$. So the open sets form a topology $\tau$. If $\mathcal F\to p$, every $\tau$-open set containing $p$ is in $\mathcal F$ by definition, and every $\tau$-neighborhood of $p$ contains one, so $\mathcal N_\tau(p)\subseteq\mathcal F$: $\mathcal F\to p$ in $\tau$.

(c) If the convergence coincides with that of $\tau$, it is topological by definition. Conversely, suppose it is the convergence of a topology $\sigma$. By 6.1(c), $U$ is $\sigma$-open exactly when $U\in\mathcal N_\sigma(p)$ for every $p\in U$. Since $\mathcal N_\sigma(p)$ is the least filter $\sigma$-converging to $p$ (6.1(a)), $U\in\mathcal N_\sigma(p)$ exactly when $U$ lies in every filter $\sigma$-converging to $p$. So $U$ is $\sigma$-open exactly when $U$ lies in every filter converging (in the given sense) to a point of $U$, that is, when $U$ is $\tau$-open. So $\sigma=\tau$: the convergence is that of $\tau$, and $\tau$ is the only topology producing it. This is the convergence form of 6.1(d) (and of 8.4(e) for ultrafilters). It contrasts with 4.4(c): there two different topologies had the same *sequence* convergence, so sequences do not determine a topology; here filter convergence does. By (b), the convergence of $\tau$ always contains the given one, so for a nontopological convergence it is strictly larger.

*Example (not asked):* on $X=\mathbb N\cup\{\infty\}$ let a filter converge to $n\in\mathbb N$ only if it is principal at $n$, and to $\infty$ if it is principal at $\infty$, or contains all cofinite subsets of the even numbers, or contains all cofinite subsets of the odd numbers. This satisfies (i) and (ii) but not (iii): the intersection of the last two filters consists of the sets containing all but finitely many natural numbers, and it does not converge. Its $\tau$ is the one-point compactification of the discrete $\mathbb N$ (13.2(d)), in which that intersection does converge to $\infty$.

**10.5 Extension: almost-everywhere convergence is not topological.** *(The solution of (c) uses the fact that $[0,1]$ is not null, which the Background before 10.5 now asks for, after erratum S4-1; the lemma below proves it along the Background's route.)*

*Hint:* (a) If $x_n\not\to x$, a neighborhood of $x$ is missed by a whole subsequence. (b) Each generation of intervals covers $[0,1]$. Pick a further subsequence with summable lengths. (c) Use (a) with the limit $0$, and the fact that $[0,1]$ is not null.

*Solution:* (a) If $x_n\not\to x$, some neighborhood $U$ of $x$ misses $x_n$ for infinitely many $n$. Enumerating these $n$ in increasing order (no choice) gives a subsequence that never enters $U$, and no further subsequence of it converges to $x$.

(b) Each generation $m$ consists of $2^m$ closed intervals covering $[0,1]$, so $f_n(t)=1$ for infinitely many $n$. For $m\ge2$ there are at least four intervals of generation $m$ and $t$ lies in at most two of them, so $f_n(t)=0$ for infinitely many $n$. (For $m=1$ the point $t=\tfrac12$ lies in both intervals; that is why $m\ge2$ is used.) So $(f_n(t))$ takes both values $0$ and $1$ infinitely often, and converges for no $t$. Now let $(f_{n_j})$ be a subsequence. Each generation is finite, so the length of the $n$th interval tends to $0$ as $n\to\infty$, in particular along $(n_j)$. Pick a further subsequence $n_{j_l}$, $j_1<j_2<\cdots$, with $|I_{n_{j_l}}|\le2^{-l}$, taking the least admissible index each time (no choice). Let $N$ be the set of $t$ lying in infinitely many of the intervals $I_{n_{j_l}}$. For every $L$, $N\subseteq\bigcup_{l\ge L}I_{n_{j_l}}$, which is a countable family of intervals of total length at most $2^{1-L}$; so $N$ is null. For $t\notin N$, $t$ lies in only finitely many of the chosen intervals, so $f_{n_{j_l}}(t)=0$ for all large $l$. Hence $f_{n_{j_l}}\to0$ almost everywhere.

(c) Suppose some topology on the set of measurable functions had the property that a sequence converges to $f$ in it exactly when it converges to $f$ almost everywhere. By (b), every subsequence of $(f_n)$ has a further subsequence converging to $0$ almost everywhere, hence converging to $0$ in the topology. By (a), $f_n\to0$ in the topology, hence $f_n\to0$ almost everywhere: there is a null set $N$ with $f_n(t)\to0$ for $t\notin N$. By (b), $f_n(t)$ converges for no $t$, so $N=[0,1]$, and $[0,1]$ would be null. It is not:

*Lemma ([0,1] is not null).* Suppose $[0,1]\subseteq\bigcup_kJ_k$ with intervals $J_k$ of total length $\lambda<1$. Enlarge each $J_k$ to an open interval $J'_k$ of length $|J_k|+(1-\lambda)2^{-k-1}$; the total length is still $<1$. Since $[0,1]$ is compact (3.5(c)), finitely many $J'_k$ cover it. But finitely many open intervals covering $[0,1]$ have total length $>1$. Let $(a_1,b_1)$ be one of them containing $0$. If $b_1\le1$, then $b_1\in[0,1]$ lies in another, $(a_2,b_2)$, with $a_2<b_1<b_2$; continue while $b_i\le1$. Each new interval contains $b_i$, which lies in none of the earlier ones (their right endpoints are $\le b_i$), so the intervals are distinct and the process stops, at some $b_r>1$. Since $a_i<b_{i-1}$ for $i\ge2$,
$$\sum_{i=1}^r(b_i-a_i)>(b_1-a_1)+\sum_{i=2}^r(b_i-b_{i-1})=b_r-a_1>1-0=1.$$
This contradiction proves the lemma.

So no such topology exists. The argument uses only that the set of functions contains the $f_n$ and $0$, as the Background says, and it works equally for functions modulo equality almost everywhere. Note that the hypothesis is about *limits*, not only about which sequences converge: (a) is applied with the specific limit $0$ (this is the I-3 erratum already applied to the statement). By 10.4, the failure is that a.e. convergence violates the subsequence principle (a), which every topological convergence of sequences satisfies.

### 10B. What each language is for

**10.6 The dictionary.** *(★; the completed table.)*

(a)

| Net language | Filter language | Settled in |
|---|---|---|
| the net $(x_d)_{d\in D}$ | its tail filter | 5.1 |
| eventually in $B$ | $B$ is a member of the tail filter | 5.1 |
| two nets that "do the same thing" | equal tail filters | 5.4 |
| converges to $p$ | $\mathcal N(p)\subseteq\mathcal F$ | 6.1 |
| the image net $(f(x_d))$ | the pushforward $f_*\mathcal F$ | 6.2 |
| frequently in $B$ | $B$ meets every member of $\mathcal F$ | 7.1 |
| cluster point | $p\in\bigcap_{B\in\mathcal F}\overline B$; equivalently, some refinement converges to $p$ | 7.1 |
| subnet | refinement $\mathcal G\supseteq\mathcal F$ | 7.3 |
| universal net | ultrafilter | 8.2 |
| every net has a universal subnet | the ultrafilter lemma | 8.6 (from 8.3) |
| Cauchy net | Cauchy filter | 10.1 |

(b) Two rows are not mere translations. "Subnet ↔ refinement" holds only up to tail filters, and it needs the construction of 7.3: the three subnet conventions disagree as nets but agree as filters (7.3(e)). "Every net has a universal subnet" has no proof within net language (8.6(c)); it is derived from the ultrafilter lemma 8.3 through 7.3.

**10.7 The proof ledger.**

*Hint:* Go row by row and keep the five columns honest: "used compactness" is not the same as "used a subnet", and "the theorem is about Hausdorff spaces" is not the same as "the proof used the Hausdorff property in a particular form".

*Solution:* (a) "Choice" means choosing points (column 1); "Max." means Zorn's lemma or the ultrafilter lemma (column 2). The traditional column is Part I's.

| Theorem | Proof | Choice of points | Max. | Subnet | Products | Hausdorff |
|---|---|---|---|---|---|---|
| Maps into products, initial topologies | traditional 2.1(b) (2.2(c)) | – | – | – | – (preimages of subbasic sets) | – |
| | filters 6.7(b) | – | – | – | 6.7(a) (6.6 for products) | – |
| | nets 6.7(d) | – | – | – | net form of 6.7(a), with 4.3 | – |
| Continuous images | traditional 3.4(a) | – | – | – | – | – |
| | filters 7.7(a) | – | – | – | – | – |
| | nets 7.7(b) | preimages (avoidable with pairs, as in 4.2) | – | yes | – | – |
| Closed subsets of compact spaces | traditional 3.4(a) | – | – | – | – | – |
| | nets 7.9(a) | – | – | yes | – | – |
| | filters 7.9(a) | – | – | – | – | – |
| Compact subsets of Hausdorff spaces are closed | traditional 3.4(a) | – (the separation lemma covers $K$ by *all* suitable open sets) | – | – | – | disjoint neighborhoods |
| | nets 7.9(b) | – | – | yes | – | unique limits |
| | filters 7.9(b) | – | – | – (a refinement, 7.1(c)) | – | unique limits |
| Closed maps | traditional 3.4(c) | – | – | – | – | disjoint neighborhoods, through 3.4(a) |
| | nets 7.9(c) | – (pairs $(V,c)$, 7.9(e)) | – | yes | – | unique limits |
| | filters 7.9(c) | – | – | – | – | unique limits |
| Closed projections | traditional 7.5(c), tube lemma 3.5(a) | – | – | – | – | – |
| | nets 7.5(a) | – | – | yes | 6.6 | – |
| | filters 7.5(b) | – | – | – | – (the product basis only) | – |
| $[0,1]$ compact | traditional 3.5(c), filters 7.10(b), nets 7.10(c) | – | – | – | – | – |
| $[0,\omega_1]$ compact | traditional 7.8(d), filters 7.8(e) | – | – | – | – | – |
| Tychonoff | tube lemma 9.1 (finite products only) | – | – | – | – | – |
| | Alexander 9.2 | uncovered points $x_i$ | Zorn | – | finite intersections of cylinders | – |
| | ultrafilters 9.3 | limits $p_i$ (none if Hausdorff) | 8.3, via 8.5 | – | 6.6 | unique limits, only to avoid choosing |
| | universal nets 9.4 | limits $p_i$ | 8.3, via 8.6 | yes | 6.6 | – |
| $\beta D$ compact | through Tychonoff 9.8 | – (Hausdorff factors, 9.3(c)) | 8.3, via 9.3 | – | Tychonoff's theorem | unique limits in $\{0,1\}$ |
| | filters 9.7 | – | 8.3, via 8.5 | – | – | – |
| Unique extensions | traditional 9.9(c) | – | – | – | – | disjoint neighborhoods (or the closed diagonal, 2.2(c)) |
| | nets 9.9(e) | – (the net of 4.2) | – | – | – | unique limits |

Two remarks. In this book the traditional proofs of 3.4(a) and 3.5(a)–(b) were written to avoid choice (the *Nets and Filters* companion recorded "separating sets, avoidable" for them). And the $[0,\omega_1]$ row inherits the well-ordering theorem from the construction of $\omega_1$ (T3(b)); none of its proofs adds a choice.

(b) *Shortest proofs.* Maps into products: the traditional 2.1(b). Continuous images: the traditional 3.4(a), with the filter proof 7.7(a) close behind. Closed subsets: traditional. Compact subsets closed and closed maps: the traditional and the filter proofs are about equally short; the net proofs need a subnet. Closed projections: the tube lemma 7.5(c) and the filter proof 7.5(b) are equally short and dual to each other ((c) shows the complement of $\pi_X(C)$ is open, (b) shows a closure point of $\pi_X(C)$ lies in it); the net proof is the longest. $[0,1]$: all three are one supremum or infimum; (a) and (b) are the same argument dualized by complements, and (c) is the familiar lim sup. Tychonoff: 9.3, once 8.5 is available. $\beta D$: 9.7. Unique extensions: (c) and (e) tie.

*Is there a row where the traditional proof is clearly the best?* Yes: maps into products and initial topologies, and continuous images. When the theorem concerns a single map and preimages do all the work, the open-set proof is shortest, because preimages commute with the operations that generate a topology. *Is there a row where the net proof is clearly the best?* No. The net proof is most natural where an analyst's intuition is already a net argument: the lim sup in 7.10(c) and density in 9.9(e). But in both rows it only ties. The filter proof is best, or the only reasonable one, when the argument needs a maximal object or builds a space: Tychonoff's theorem, $\beta D$, and 7.6. A subnet never made a proof shorter.

**10.8 Nets are not redundant.**

*Hint:* Ask in each case what the indices were *for*, and what the finite subcover was *for*.

*Solution (model paragraph, by parts):* (a) Nets earned their place wherever indices did real work: selecting witnesses without a choice function (4.2; the pairs in 7.9(e)), modelling unordered sums and Riemann sums in the form analysts already use (4.7, 10.3), giving a concrete picture of "the same indices in both coordinates" (7.5(a)), and the lim sup in 7.10(c). In each case the indices were scaffolding that 5.4 can rebuild from the filter, and 5.5 shows that the scaffolding cannot even be collected into a set. Even the main subnet theorem, 7.3, works by building indices out of the members of a filter. (b) Traditional open-cover proofs remain the fastest for statements about one map and its preimages (2.1(b), 3.4(a)), and the tube lemma is as short as the filter proof for closed projections (7.5). But when they need a maximal object, as in Alexander's lemma (9.2), they become a disguised filter argument with the topology still attached; 9.3 separates the two. (c) Wherever a proof needed maximality, a space built from convergence data, or points that are themselves limits, the work happened in filter language: 7.6 (the test space *is* a filter), 8.3–8.6 (8.6 had to borrow from filters), 9.7 ($\beta D$), and 10.4 (a topology recovered from a convergence). Filters are intrinsic (they form a set, 5.5), canonical (5.4), and maximal objects among them exist directly (8.3). In short: think with nets and prove with filters, and remember that the filter is the invariant, what remains when the choice of indexing is forgotten.

**Exit 10.** *(★; note.)* An $\varepsilon$-small set has all distances $<\varepsilon$, so its diameter is $\le\varepsilon$ (it may equal $\varepsilon$); a set of diameter $<\varepsilon$ is $\varepsilon$-small. So a filter with members of diameter $<\varepsilon$ for every $\varepsilon$ has $\varepsilon$-small members for every $\varepsilon$, and conversely an $\varepsilon/2$-small member has diameter $\le\varepsilon/2<\varepsilon$. The sets $\{(x,y):\rho(x,y)<\varepsilon\}$ are the basic entourages of the metric uniformity (16.1(c)), and 16.3(a) defines Cauchy filters by exactly this condition.
