# *Topology Through Problems I*: notes on Part II, Chapters 4–10 (v1)

*Session I-2 (drafting), 2026-12-08. The companion to `chapters/Topology-Through-Problems-I-Ch04-10-v1.md`, which converts* Nets and Filters *(v2) into Part II. Contents: guidance for the solutions agent, the solutions-needed list, a summary of changes to the source and to the outline, open questions, and the check results. The ledger has the full registers.*

## 1. For the solutions agent: how to adapt the *Nets and Filters* companion

Outline §10 says the solutions for Chapters 4–10 adapt the author's existing *Nets and Filters* companion. Do this:

1. **Renumber** by NF Part $p$ → Chapter $p+3$ (same problem order), E.1–E.3 → 10.6–10.8, and 0.1 → 2.2, 0.2 → 3.4, 0.3 → T2, 0.4 → T1, 0.5 → T3, 0.6 → 1.5. Note **0.2(a)–(c) → 3.4(a)** and **0.2(d) → 3.4(b)**: the outline's example "0.2(d) → 3.4(d)" is wrong (3.4(d) is the extreme value theorem). NF 0.1(c), when cited for initial topologies, becomes 2.1(b).
2. **Re-split** the entries of the problems that now have lettered parts (table below).
3. **Replace** solutions of parts that are now "recall" parts with a one-line pointer to the Part I solution (table below).
4. **Add** entries for the new guided parts and for the Bridges' claims if the companion lacks them, and the completed dictionary (NF's companion has it; renumber its "settled in" column).
5. Coverage rule (outline §10): every ★★ and ★★★ problem, every Two, Three and Four proofs problem (so also 9.1, which is ★), and the ★★ exits (none in Part II: all Part II exits are ★).

**Problems that gained lettered parts.**

| Here (NF) | New parts | What is new |
|---|---|---|
| 4.2 (1.2) | (a) "if"; (b) construction; (c) why all pairs | (a) and the directedness check in (b) are new wording |
| 4.3 (1.3) | (a) forward; (b) converse via 4.2 and 1.3(a)(iv) | Route for (b) is prescribed: $f(\overline A)\subseteq\overline{f(A)}$ |
| 5.3 (2.3) | (a), (b) | Split only |
| 6.4 (3.4) | (a) (i)⇒(ii) with the base $A\cap U$; (b) (ii)⇒(i) | (b) is new wording |
| 6.6 (3.6) | (a) prove; (b) nets; (c) where finiteness is used; (d) box topology | Split only |
| 7.4 (4.4) | (a) (i)⇔(ii); (b) (ii)⇔(iii); (c) (iii)⇔(iv) | Guided routes added: closures of filter members and 7.1(b); FIP family generates a filter; 5.4, 7.1(a), 7.2 |
| 8.5 (5.5) | (a), (b) | Split only |
| 9.3 (6.3) | (a) the proof; (b) empty products; (c) Hausdorff case | Split only |
| 9.7 (6.7) | (a) $\mathcal U$ ultrafilter and $\mathcal W\to\mathcal U$; (b) compactness, Tychonoff? | Split only |
| 10.2 (7.2) | (a) filters ⇒ nets ⇒ sequences; (b) sequences ⇒ filters; (c) choice | (b) route prescribed: $B_n$ of diameter $<1/n$, made decreasing, $x_n\in B_n$, limit is a cluster point, then 10.1(c) |
| 10.6 (E.1) | (a), (b) | Split only |
| 10.7 (E.2) | (a) the ledger (items 1–5); (b) the questions | Split only |
| 10.8 (E.3) | (a) nets, (b) covers, (c) filters | Split only |

**Parts that are now "recall and compare".** 4.5(d) (= 3.7(a)); 6.5(c) first sentence (T1 = 1.6(c)); 6.7(c) (special cases = 2.1(d)); 7.5(c) (tube lemma = 3.5(a): only the step "$X\setminus\pi_X(C)$ is open" needs a solution); 7.7 traditional (= 3.4(a)); 7.9(c) traditional and (d) (= 3.4(c)); 7.10(a) (= 3.5(c)); 9.1(a)–(b) (= 3.5(b)). The solution of 9.1 is its part (c).

**Changed statements.** 6.7(a) now also asks for the **net** version (export E12): derive it from the filter version through 5.1, 6.1(b) and 6.2(a) (the tail filter of $(f_i(x_d))$ is $(f_i)_*$ of the tail filter). Write 6.7(a) in full: it is an export.

## 2. Solutions-needed list

| Problem | ★ | Intended route and traps |
|---|---|---|
| 4.2 | ★★ | (b) The pairs $(U,a)$ are preordered by $(U,a)\le(V,b)$ iff $V\subseteq U$; directed because $U\cap V$ is an open neighborhood and meets $A$ (only existence is needed). No choice anywhere. (c) Choosing one point per neighborhood is a choice function on $\mathcal N(p)$; the pairs make every candidate an index. |
| 4.4 | ★★ | (a) If $s_n\to x$ with $s_n\in S$, then for $i\notin\bigcup_n\operatorname{supp}s_n$ every $s_n(i)=0$, so $x_i=0$ by continuity of $\pi_i$; the union is countable by T2 (countable choice). $S\supseteq A$ is dense (4.1(a)) and $\mathbf 1\notin S$. (b) Finite intersections: eventually in both. $X\setminus S$: a sequence converging to $x\notin S$ that is frequently in $S$ has a subsequence in $S$ (least indices) converging to $x$, contradicting (a). (c) $\tau\subseteq\tau_{\mathrm{seq}}$; a $\tau$-convergent sequence is eventually in every $\tau_{\mathrm{seq}}$-open set around its limit by definition; conversely $\tau_{\mathrm{seq}}$ is finer. |
| 4.6 | ★★ | (a) Basic neighborhoods $(a,\omega_1]$ contain $a+1<\omega_1$ (T3(d)). (b) The range of a sequence is countable; T3(c) gives a strict upper bound $\alpha$; $(\alpha,\omega_1]$ misses the sequence. No countable base: 4.5(b). (c) $[0,\omega_1)$ is totally ordered, hence directed. |
| 4.7 | ★★ | (b) Cauchy property of the net: beyond $F_0$, $|a_i|=|s_{F_0\cup\{i\}}-s_{F_0}|<\varepsilon$ for $i\notin F_0$. Countability: $\bigcup_n\{i:|a_i|\ge1/n\}$, a countable union of finite sets: **countable choice** (T2), which NF did not flag. (c) *(Harder.)* "Only if": bound $\sum_{i\in F}a_i^+$ using $F_0$; "if": positive and negative parts are summable by (a). (d) by (c). (e) $\{1,\dots,N\}\supseteq F_0$ for large $N$. |
| 5.4 | ★★ | (a) Upper bound of $(B,b)$, $(C,c)$: $(B\cap C,x)$ for any $x\in B\cap C\ne\varnothing$. Not a partial order once $|X|\ge2$: $(X,b)$ and $(X,b')$. (b) The tail at $(B,b)$ is exactly $B$. |
| 5.5 | ★★★ | (c) If a set $N$ contained all nets in $X$, the index sets of its members would include every nonempty set $S$ (constant nets with the indiscrete preorder), so $\bigcup$ of the domains would contain every set: Russell/Cantor-type contradiction. Note $X\neq\varnothing$ is needed for constant nets. |
| 6.3 | ★★ | (a) $(U\cap E)\setminus\{a\}\ne\varnothing$ is exactly $a\in\overline{E\setminus\{a\}}$. (b) $[-\infty,+\infty]$ carries the order topology (now said in the text); the sequence case gives the Fréchet filter. (c) The condition means: $g(x)\ne b$ for $x$ in some punctured neighborhood of $a$ (given that $g\to b$). Counterexample: $g\equiv0$, $b=0$, $f=\mathbf 1_{\{0\}}$, $L=0$. (d) Countable choice: $x_n\in B_n\setminus g^{-1}(W)$ with $B_n$ decreasing. (e) **Trap:** a sequence whose tail filter refines $\mathcal N^*_E(a)$ is only *eventually* in $E\setminus\{a\}$; change finitely many terms. |
| 6.5 | ★★ | (a) Reverse: $\{U\cap V\}$ is a filter base when $p,q$ cannot be separated. Nets: Hausdorff iff nets have unique limits. (b) Every filter converges to every point. (c) Neighborhoods are cofinite; distinct points leave each finite set. |
| 6.6 | ★★ | (c) A basic neighborhood is a *finite* intersection of cylinders, and a filter is closed under finite intersections. (d) The box topology on $\{0,1\}^{\mathbb N}$ is discrete; $x_n=\mathbf 1_{\{n\}}$ converges coordinatewise to $0$ but never enters $\{0\}$. |
| 6.7 | ★★ | Three proofs. (a) As 6.6 with subbasic sets $f_i^{-1}(V)$; nets via tail filters. (b) $g$ continuous at $z$ iff $g_*\mathcal N(z)\to g(z)$; apply (a) and $(f_i\circ g)_*=(f_i)_*g_*$. (d) 4.3 plus the net form of (a). **Export E12: full solution of (a).** Comparison: the traditional proof (2.1(b)) checks preimages of subbasic sets; filters show *why* (convergence is coordinatewise); nets need 4.3. No choice in any proof. |
| 7.1 | ★★ | (c) $\{B\cap U\}$ is a filter base exactly when $p$ is a cluster point. |
| 7.2 | ★★ | (b) Directedness needs: given $d$ and a neighborhood $U$, some $e\ge d$ has $x_e\in U$ (cluster point). Starting index $(d_0,X,d_0)$. $\phi$ need not preserve order. |
| 7.3 | ★★★ | Main argument. (b) Directed: $(B_1\cap B_2,d,e)$ with $d\ge d_1,d_2$ and $e$ from (a). Subnet: indices above $(X,d_0,e_0)$ have $e\ge d\ge d_0$. Tail at $(B,d,e)$ is exactly $B\cap T_d$: "$\supseteq$" uses that the preorder ignores $e$, so $(B,d,e')\ge(B,d,e)$ for every admissible $e'$. (c) The tails $B\cap T_d$ generate $\mathcal G$ because $\mathcal T\subseteq\mathcal G$. (e) Willard ⇒ Kelley: order-preserving with cofinal image gives "eventually $\phi(e)\ge d$". Kelley ⇒ AA: 7.2(a). "Same subnets up to tail filters" needs every refinement realized by a *Willard* subnet; the triples of (b) are not order-preserving, so use the variant in the trap paragraph below. (f) $\phi(n)=\lceil n/2\rceil$. |
| 7.4 | ★★ | Routes now prescribed in (a)–(c); see §1. Choice-free throughout. Empty $X$: all four conditions hold vacuously. |
| 7.5 | ★★ | Three proofs. (a) The net $c_{(U,c)}=c$; second coordinates have a convergent subnet (7.4(iv)); the first coordinates of the subnet still converge to $p$ (subnet of a convergent net), so the subnet converges to $(p,k)$ by 6.6; $C$ closed. (b) Base nonempty because $p\in\overline{\pi_X(C)}$. For $(p,k)$: a basic neighborhood $U\times V$ meets $C$ because $V$ meets $\pi_K(C\cap(U\times K))$. (c) If $p\notin\pi_X(C)$, $\{p\}\times K\subseteq W=(X\times K)\setminus C$; tube lemma. (d) Subnet: (a); product convergence: (a); (b) uses only the definition of cluster point and the product basis. |
| 7.6 | ★★★ | (a) Unions containing an $\infty$-set contain some $B\cup\{\infty\}$, so lie in the family by upward closure; $\infty\in\overline K$ since every $B\ne\varnothing$. (b) $\pi_X(\overline\Delta)$ is closed and contains $K$, so contains $\infty$: some $(\infty,k)\in\overline\Delta$. Then for $B\in\mathcal F$ and $V\ni k$ open, $(B\cup\{\infty\})\times V$ meets $\Delta$, so $B\cap V\ne\varnothing$. (c) The topology at $\infty$ *is* the filter. |
| 7.7 | ★★ | Three proofs. (a) Surjectivity makes the $f^{-1}(B)$ nonempty. (b) Choice of preimages (full choice). (c) The filter proof pulls back sets, which needs no choice. |
| 7.8 | ★★★ | (a) Least-index minima: $n_1$ the least index of $\min\{x_n\}$, $n_2>n_1$ the least index of $\min\{x_n:n>n_1\}$, …; no choice. (b) Supremum exists by T3(c) (countable choice); neighborhood base $(a,c]$ from 1.5(b). (c) Cover by $[0,\alpha)$. (d) Least $\gamma$ with $[0,\gamma]$ not finitely covered; successor and limit cases. (e) If $c=0$, $\{0\}$ is open; else $[0,a]$ misses some $B_1$, so $(a,c]$ meets every $B\cap B_1$. (f) Range of a sequence has a strict upper bound $\alpha$ (T3(c)), so $[\alpha,\omega_1)$ is not in its tail filter. |
| 7.9 | ★★ | Three proofs; traditional = 3.4(a), (c). Net proof of (b): 4.2 then 7.4(iv) and unique limits. (e) Yes: index by pairs $(V,c)$, $c\in C$, $f(c)\in V$, as in 4.2; no choice. |
| 7.10 | ★★ | Three proofs. (b) For $\varepsilon>0$: $[0,c-\varepsilon]$ misses some $B_1$ (if $c-\varepsilon\ge0$), $[0,c+\varepsilon/2]$ meets $B\cap B_1$. (c) Use $d_1$ with $\sup T_{d_1}<c+\varepsilon$ and any $d_2\ge d,d_1$. (d) Bolzano–Weierstrass gives sequential compactness; compactness then needs 3.6(e) (Lebesgue numbers and total boundedness). |
| 8.2 | ★★ | (c) Two proofs: by 7.1(c) a refinement converges, and an ultrafilter equals its refinements; by the dichotomy, a neighborhood $U$ not in $\mathcal U$ gives $X\setminus U\in\mathcal U$, which misses $U$. |
| 8.3 | ★★ | Empty chain: $\mathcal F$ itself is the upper bound (work in the poset of filters containing $\mathcal F$). (b) A nonprincipal ultrafilter contains no finite set (8.1(b)). |
| 8.4 | ★★ | (a) $X\setminus B$ meets every member of $\mathcal F$, else $B\in\mathcal F$. (e) via (c) and 6.1(d). |
| 8.6 | ★★★ | Main argument. (a) Ultrafilter $\mathcal U\supseteq$ tail filter (8.3), subnet with tail filter $\mathcal U$ (7.3(c)), universal by 8.2(b). (b) 7.2(a), 8.2(c), 7.4. (c) Stalls at maximality: Zorn on subnets fails because subnets do not form a set (5.5) and "subnet of" is not antisymmetric; one is forced back to filters. |
| 8.7 | ★★ | $\mu(\varnothing)=0$ from $\mu(X\cup\varnothing)$; monotone; $\mu(A)=\mu(B)=1$ forces $\mu(B\setminus A)=0$, so $\mu(A\cap B)=1$. (b) Singletons all have measure 0, $\mathbb N$ has measure 1. |
| 8.8 | ★★★ | (a) $x_*\mathcal U$ is an ultrafilter containing $[-M,M]$; compactness and Hausdorff. (b) $\mathcal U$ contains the cofinite filter. (d) $1$ if the even numbers lie in $\mathcal U$, else $-1$; the shift swaps them. (e) *(Harder.)* ⇒: ultrafilter containing the cofinite filter and $\{n_k\}$ (Zorn); ⇐: the sets $\{n:|x_n-c|<1/k\}$ lie in $\mathcal U$, hence are infinite; pick increasing least indices. |
| 9.1 | ★ (Four proofs) | Recall 3.5(b). (c) The finite-subcover step is applied once per factor; infinitely many factors give infinitely many intersections of tubes, which need not be open. |
| 9.2 | ★★★ | (a) Zorn on the open covers containing a given cover with no finite subcover (chains: a finite subfamily of the union lies in one member). Maximal $\mathcal C$: if $x\in U\in\mathcal C$ and $x\in S_1\cap\dots\cap S_n\subseteq U$ with no $S_j\in\mathcal C$, maximality gives $S_j\cup(\text{finite union from }\mathcal C)=X$ for each $j$, hence $U\cup(\text{finite})=X$. (b) If the cylinder members do not cover some factor, choose a missing point in each factor (choice function); empty factors give an empty, compact product. (c) Zorn in (a), a choice function in (b). |
| 9.3 | ★★ | **Export E11: full solution.** (a) Ultrafilter $\mathcal U$ on the product; $(\pi_i)_*\mathcal U$ converges in compact $X_i$ (8.5, the choice-free direction: 7.4 and 8.2(c)); choose limits $p_i$; 6.6 gives $\mathcal U\to p$; 8.5 (the direction using 8.3). (b) $I=\varnothing$: one point. Some $X_i=\varnothing$: empty product, compact; no ultrafilters. (c) Hausdorff factors have unique limits, so $p$ is determined. |
| 9.4 | ★★ | Four proofs. (a) Universal subnet (8.6), coordinate nets universal (pushforward, 8.2), converge by 8.6(b), choose limits, 6.6. (b) Comparison table: Zorn in 9.2(a), 9.3 (via 8.3), 9.4 (via 8.6); coordinates chosen in 9.2(b), 9.3, 9.4; finiteness in 6.6 or subbasic intersections in 9.2(a). |
| 9.5 | ★★★ | (a) Finite topology ⇒ compact; $(\star_i)$ is a point of $\prod Y_i$ without choice. (b) FIP: finitely many choices for finitely many indices, $\star$ elsewhere. Then 7.4(ii) (choice-free) and Tychonoff. $\star_i=X_i\notin X_i$ by foundation. |
| 9.7 | ★★ | (a) $\mathcal U$ is an ultrafilter by 9.6(a) and the dichotomy for $\mathcal W$. Convergence: basic neighborhoods of $\mathcal U$ are $\widehat A$ with $A\in\mathcal U$, i.e. $\widehat A\in\mathcal W$. (b) 8.5 (uses the ultrafilter lemma); no Tychonoff. |
| 9.8 | ★★★ | Two proofs. (a) Injective; the coordinate at $A$ pulls back the subbasic sets to $\widehat A$ and $\widehat{D\setminus A}$, which form a basis. (b) Each condition involves finitely many coordinates, so is closed; monotonicity and $\chi(\varnothing)=0$ follow. (c) Closed subset of a compact cube (9.3; Hausdorff factors, so no coordinate choices). |
| 9.9 | ★★ | (a) Compactness (choice-free direction) and Hausdorff. (b) For $V\ni\bar f(\mathcal U)$ open, choose $O$ with $\bar f(\mathcal U)\in O\subseteq\overline O\subseteq V$ (3.4(b)); then $\widehat{f^{-1}(O)}$ is a neighborhood of $\mathcal U$ mapped into $\overline O$, because a filter containing a closed set has its limit in it. (c) Density of $\iota(D)$ and 2.2(c)'s equalizer fact (or Hausdorff). (e) The net of 4.2 for $A=\iota(D)$; 4.3; unique limits (6.5). |
| 9.10 | ★★ | (a) Split $\{n_k\}$ into even and odd $k$: disjoint clopen hats. (b) 9.7, 7.4(iv); $\widehat{\{m\}}$ is an open neighborhood of $e_m$, and a subnet cannot stay at index $m$. |
| 9.11 | ★★★ | (a) $x_*\mathcal U\to\lim_{\mathcal U}x_n$ by definition. (b) *(Harder.)* Injective by restriction to $\mathbb N$; surjective: a continuous $g$ is bounded and equals $\overline{g\circ\iota}$ by 9.9(c); sums and products by uniqueness of extensions. |
| 10.2 | ★★ | Routes prescribed in (a)–(b); countable choice in (b). |
| 10.3 | ★★ | (a) Common upper bound: the union of the points, with any tags; not antisymmetric because tags differ. (b) Uniform continuity (3.6(b)): if $P\le R$ and $\operatorname{mesh}P<\delta$, then $|S(P)-S(R)|\le\varepsilon(b-a)$; compare $P,Q\ge P_0$ through a common upper bound. (c) Total preorder, so directed; a partition with mesh $<\delta$ is within $\varepsilon(b-a)$ of the integral, by (b). |
| 10.4 | ★★ | (b) $U\cap V$: a filter converging to a point of both contains both. (c) If the convergence is that of $\sigma$, its open sets are the $\sigma$-open sets by 6.1(c). |
| 10.5 | ★★★ | (a) Least-index subsequence staying outside a neighborhood. (b) Each $t$ lies in at least one interval of each level and outside another for $m\ge1$. Subsequence: lengths $\to0$; pick a further subsequence with summable lengths; the points in infinitely many of its intervals form a null set (tail sums), with the elementary definition of null set now in the Background paragraph. (c) By (a), the topology would make $f_n\to0$, but $f_n\not\to0$ a.e. |
| 10.7 | ★★ | Use the choice tags in the text; the companion's completed ledger, renumbered. Add the Part I traditional proofs (3.4, 3.5, 2.1(b)) as the traditional column. |
| 10.8 | ★★ | Essay; model answer from the companion, renumbered. |

**Bridges and the worked example (check, no entries needed).** Bridge before 7.3: the triples for $0,1,0,1,\dots$ and $\mathcal G=\{B\ni0\}$. Bridge before 8.6: no subsequence of $(n)$ is universal. Worked example in Ch. 6: pushforwards of $\mathcal N(0)\subseteq\mathcal N^*_{\mathbb R}(0)\subseteq\mathcal R$ along the sign function are the filters of supersets of $\{-1,0,1\}$, $\{-1,1\}$, $\{1\}$.

**One trap to check in the companion: 7.3(e).** "Up to tail filters, all three conventions produce the same subnets" requires that every refinement of the tail filter is the tail filter of some *Willard* (order-preserving, cofinal) subnet. The triple construction of 7.3(b) is not order-preserving as it stands, since $\phi$ ignores the order of $e$. The fix (checked by I-2): index by the pairs $(B,e)$ with $B\in\mathcal G$ and $x_e\in B$, preordered by $(B,e)\le(B',e')$ when $B'\subseteq B$ and $e\le e'$, and put $\phi(B,e)=e$. It is directed: given $(B_1,e_1)$ and $(B_2,e_2)$, take $d\ge e_1,e_2$ and use 7.3(a) to find $e\ge d$ with $x_e\in B_1\cap B_2$. The map $\phi$ is order-preserving, and its image is cofinal because $(X,d)$ is an index for every $d$. The tail at $(B,e)$ is exactly $B\cap T_e$, so the tail filter is $\mathcal G$. Hence Willard subnets already realize every refinement, and the three conventions agree up to tail filters. If the companion's solution argues differently, check it against this; do not change the statement.

## 3. Summary of changes to the source (full list in the ledger, §9)

- Introduction → "Why nets and filters" at the start of Chapter 4: five senses, three-proofs table (renumbered, with Part I as the traditional column), roadmap, prerequisites and conventions trimmed to Part I pointers, how to work (NF ★ replaced by an explicit skip list), Core proof path for Part II, suggested routes (renumbered; short course asks readers to read 6.7(a)), choice list (extended), dictionary (renumbered), references kept as "Sources".
- Each chapter: `## Core proof path`, Definitions, problems, Checkpoint (kept), one-line Exit (new). Sections 9A, 9B, 10A (new heading), 10B.
- Recall-and-compare edits: 7.5(c), 7.7 lead, 7.9 lead/(c)/(d), 7.10(a), 9.1(a)–(b), plus terminology recalls in 4.5, 6.5(c), 6.6(d), 6.7, 7.5, 7.8, 9.2, 9B, 10A.
- Statement changes: 6.7(a) adds the net form (E12); 4.5(d) becomes a recall; 6.3(b) specifies the topology on $[-\infty,+\infty]$; 8.8 points to 8.3(b); 10.5 gets a Background paragraph on null sets.
- Additions: guided parts in 4.2, 4.3, 6.4, 7.4, 10.2; Bridges before 7.3 and 8.6; Worked example in Ch. 6; choice tags throughout.
- Outline correction: "0.2(d) → 3.4(d)" should read 3.4(b).

## 4. Open questions (also in the ledger, §12)

1. Keep the extra choice tags that *Nets and Filters* did not have (4.1(b), 4.4(a), 4.6(b), 4.7(b), 6.3(d), 7.8(b), (f), and uses through 8.3)?
2. Are the added lettered parts and guided steps acceptable under "keep the text intact"? Every original sentence is kept.
3. One-line exits have no lettered parts, unlike I-1's exits. Uniform format?
4. Keep the new 10A heading?
5. "Why nets and filters" sits inside Chapter 4 before its Core proof path. Should final assembly turn it into a Part II opening page?
6. Short course: keep NF's omission of 6.7 (with the added sentence), or remove 6.7 from the omission list?

## 5. Checks run (style guide §10)

1. Links: 344 internal links; all resolve against the union of the anchors of `Ch01-03-v1.md` and `Ch04-10-v1.md` (links to Part I anchors resolve once the parts are merged). No duplicate anchors across the two files.
2. Numbering: Chapter 4: 4.1–4.7; 5: 5.1–5.5; 6: 6.1–6.7; 7: 7.1–7.10; 8: 8.1–8.8; 9: 9.1–9.11; 10: 10.1–10.8 (56 problems). Each `problem-C-N` anchor matches its header; every link text `C.N` matches its target `problem-C-N`, every `T*n*` matches `toolkit-t*n*`.
3. Stars: all 56 problem headers and all 7 exit headers carry a star rating.
4. Solutions: every ★★ and ★★★ problem and every Two/Three/Four proofs problem is in §2.
5. No new Theorem (cited). The only outside input, Lebesgue measure in 10.5, is replaced by an elementary definition of null sets in a Background paragraph, so nothing is used unproved.
6. Old numbers: no "Part 0–7", "E.1–E.3", "0.x" or "companion" references remain outside the opening note. Every renumbered reference was compared against the source problem by problem (mapped NF references vs. the links in each new problem); every difference is a deliberate Part I pointer, an added guided step, or a recall edit listed above. The only plain-text (unlinked) problem number is 15.3 (Part III).
7. PDF rendering: not run in this session (no build requested); the file uses only the constructs of the Part I file.
