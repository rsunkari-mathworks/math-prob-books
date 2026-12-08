# *Topology Through Problems I*: notes on the toolkit and Chapters 1–3 (v1)

*Session I-1 (drafting), 2026-12-08. The companion to `chapters/Topology-Through-Problems-I-Ch01-03-v1.md`. Contents: the solutions-needed list, changes to the outline, open questions, and the check results. The ledger has the full registers.*

## 1. Solutions-needed list

Coverage rule: every ★★ and ★★★ problem, every Two proofs problem, and every prerequisite problem. There are no Two proofs or prerequisite problems in these chapters. The toolkit problem T3 (★★), the three exits (★★) and the Challenge part 2.4(c) are included. The ★ problems are routine, but some have traps, which are listed at the end of this section.

| Problem | Parts | Intended route and traps |
|---|---|---|
| T3 ★★ | (a)–(d) | (b) Take the least $w_0$ with an uncountable initial segment. Every proper initial segment of $\Omega$ is an initial segment of $W$ below some $w<w_0$, so it is countable, and $\Omega$ is uncountable by the choice of $w_0$. (c) Strict upper bound: $\bigcup_{c\in C}[0,c]$ is countable by T2, which uses countable choice to enumerate the segments. Supremum: the least element of the nonempty set of upper bounds. For $C=\varnothing$, any element is a strict upper bound and the supremum is $0$. (d) A successor of $x<\omega_1$ lies in $[0,\omega_1)$ because $\Omega$ has no greatest element. $\omega_1$ is not a supremum of a countable $C\subseteq[0,\omega_1)$ because $C$ has a strict upper bound in $[0,\omega_1)$. |
| 1.4 ★★ | (a)–(d) | (a) $y\mapsto d(x,y)$ is continuous, or use the triangle inequality directly. (b) uses homogeneity and the triangle inequality along a line: segments. (c) Discrete metric: $B(x,1)=\{x\}$ is closed, while $\overline B(x,1)=X$. For $\{0\}\cup[1,2]$: $B(0,1)=\{0\}$, while $\overline B(0,1)=\{0,1\}$. (d) $\min(d,1)$: small balls coincide. Arctan: a continuous strictly increasing bijection onto $(-\pi/2,\pi/2)$ with continuous inverse, so the balls nest. The sequence $x_n=n$ is Cauchy for the arctan metric and does not converge. |
| Exit 1 ★★ | (a)–(c) | (a) Transport $f^{-1}$ of the topology of $Y$. Answers to (b): T1, Hausdorff, discrete and "isolated point" pass to finer topologies; indiscrete, "dense" and "converges" pass to coarser ones. Counterexamples: the identity from discrete to indiscrete, and $\mathbb Q$, which is dense in $\mathbb R$ but not in discrete $\mathbb R$. All of them are preserved by homeomorphisms. (c) $(0,1)\cong\mathbb R$ by $\tan(\pi(x-\tfrac12))$; for the ball equality, compare $d$ with $\min(d,1)$ on $\mathbb R$. |
| 2.1 ★★ | (a)–(e) | (a) For $x\mapsto x^2$, the open sets are the preimages of open subsets of $[0,\infty)$; they are symmetric, so the topology is not Hausdorff ($x$ and $-x$ cannot be separated). (b) The characterization needs the property in both directions: apply it to $1:(X,\tau)\to(X,\tau)$, which gives the $f_i$ continuous for $\tau$, so $\tau\supseteq$ the initial topology; then apply it to $1:(X,\tau_{\rm init})\to(X,\tau)$. (c) Subbases of subbases. (d) Embedding: a homeomorphism onto the image means the open sets of $X$ are exactly the sets $f^{-1}(V)$. (e) A finite intersection of subbasic sets is handled by the maximum of finitely many $N$'s. **Export E12 (first half): write the solution to 2.1(b) in full.** |
| 2.3 ★★ | (a)–(e) | (d) Saturated open $A$: for $V\subseteq q(A)$, $(q|_A)^{-1}(V)=q^{-1}(V)$, because $A$ is saturated. The closed case is the same with closed sets. For the counterexample, $q$ is closed because the images of closed subsets of the two pieces are closed in $\mathbb R$. The inverse of $q|_A$ jumps at $1$: points $1-\varepsilon$ have preimages near $1$, while $1$ has preimage $2$. |
| 2.4 ★★ | (a)–(c), with a Challenge part | (a) A nonempty open $U$ contains an interval; $U+\mathbb Q=\mathbb R$. A continuous map out of an indiscrete space into a Hausdorff space is constant. (b) The saturation of an open $U$ is $U$ union the swap of $U$ minus the origins; this is open. Any neighborhoods of the two origins contain $q((-\varepsilon,\varepsilon)\setminus\{0\})$, so they meet. (c) Open case: products of open maps are open, using basic sets $U\times W$. Challenge: $W$ is open as a union of sets defined by strict inequalities between continuous functions. $\mathbb Z\times\mathbb Q\subseteq W$ because $x$ is rational and $c_n$ irrational, so $|x-c_n|>0$. Then $W$ is saturated, since the only nontrivial fibers are $\mathbb Z\times\{x\}$. Given $V\ni[\mathbb Z]$ and $\delta$: $q^{-1}(V)\supseteq(n-\varepsilon_n,n+\varepsilon_n)$, with $\varepsilon_n<\tfrac12$ without loss of generality. Pick $n$ with $\lvert c_n\rvert<\delta/2$ and a rational $x$ with $\lvert x-c_n\rvert<\min(\varepsilon_n/2,\delta/2)$. Then $(n+\varepsilon_n/2,x)\notin W$ (other integers are at distance $\ge\tfrac12$), and it is alone in its fiber. So $W$ is open and saturated but its image is not open: $q\times1_{\mathbb Q}$ is not a quotient map. Note the coordinate order $(y,x)$, which is swapped relative to CT 8.8(c). |
| 2.5 ★★ | (a)–(c) | (a) Make sure the generated relation really has the classes claimed: zigzags $x\sim a\sim a'$ require $f(a)=f(a')=x$. Open embedding: an open $W\subseteq Y\setminus A$ is open in $Y$ and saturated. (b) Uses the final topology of the disjoint union composed with the quotient (2.3(d) composites). |
| Exit 2 ★★ | (a)–(c) | (a) With the coarsest topology on $X$, maps *out of* $X$ are hard to make continuous; the universal property for maps out would characterize nothing. Test with the identity map. (b) Equalizer: the subspace and 2.1(d); coequalizer: the quotient and 2.3(b). (c) Discussion. The underlying-set functor has adjoints on both sides (discrete and indiscrete); this may be mentioned, not required. |
| 3.2 ★★ | (a)–(d) | (b) Closure: $(0,y)$ with $|y|\le1$ is a limit of $(1/(\arcsin y+2\pi k),y)$. Path argument: $\{t:\gamma_1(t)=0\}$ is closed, so it has a maximum $t_0<1$. On $(t_0,1]$ the path lies in $S$, so $\gamma_2=\sin(1/\gamma_1)$. Since $\gamma_1(t)\to0$ as $t\downarrow t_0$, the image $\gamma_1((t_0,t_0+\eta))$ contains an interval $(0,\rho)$, which contains points with $\sin(1/x)=\pm1$. The $t_k$ can be chosen canonically (for example as suprema), so no choice is needed. (c) **Export E13 (second half): write in full.** Countably many components: each contains a point with rational coordinates. (d) $\mathbb R\setminus\{p\}$ has two path components and $\mathbb R^2\setminus\{q\}$ has one. $[0,1)\setminus\{0\}$ is connected, while $(0,1)$ minus any point is not. |
| 3.3 ★ | (a) | Routine, but **Export E13 (first half): write the solution to 3.3(a) in full** (exports are cited by number). |
| 3.5 ★★ | (a)–(d) | (a), (b) are choice-free as guided: cover by *all* admissible basic sets or tubes. (c) Show $s>0$, that $s$ is attained, and that $s<1$ is impossible, using a cover member around $s$. (d) The product topology on $\mathbb R^n$ is the Euclidean one by 2.2(a). Closed and bounded sets lie in a cube and are closed in it. |
| 3.6 ★★★ | (a)–(f) | (a) If $\operatorname{diam}S<\delta$ and $x\in S$, choose $i$ with $d(x,X\setminus U_i)=f(x)\ge\delta$; then $S\subseteq B(x,\delta)\subseteq U_i$. $X$ must be nonempty for the minimum; for empty $X$ the statement is vacuous. (b) A set $\{x,x'\}$ with $d(x,x')<\delta$ lies in some $g^{-1}(B(y,\varepsilon/2))$, so $d(g(x),g(x'))<\varepsilon$. (c) The "finitely visited" balls cover $X$; a finite subcover is visited only finitely often in total, which is impossible for a sequence indexed by $\mathbb N$. (d) Dependent choice: pick $x_{n+1}$ outside $\bigcup_{k\le n}B(x_k,\varepsilon)$. (e) Diagonal argument as guided. Lebesgue numbers for sequentially compact spaces: a subsequence $x_{n_k}\to x$, with $x\in U$ and $B(x,2/m)\subseteq U$, gives a contradiction for large $k$. Then balls of radius $\delta/3$ have diameter $\le2\delta/3<\delta$. (f) The table: (c) no choice, metric used for balls of radius $1/k$; (d) dependent choice, metric used for distances; (e) countable choice twice, metric used for $1/k$-nets. In $[0,\omega_1)$ the failing step is "sequentially compact ⇒ Lebesgue number/total boundedness" (no metric); in $\beta\mathbb N$ the failing step is (c) (no countable neighborhood base). |
| 3.7 ★★ | (a)–(c) | (c) Injectivity of $x\mapsto r_x\in(x,b_x)\cap\mathbb Q$: if $x<x'$ are both in $C$ with the same rational, then $x'\in(x,b_x)$, so $x'$ is covered by an open interval, which contradicts $x'\in C$. The interval chosen for $x$ is a choice (countable choice; or well-order $\mathbb Q$ and pick the least rational in some $(x,b)$; the choice of $b$ can be avoided by taking the union of the admissible intervals). Non-second countability is choice-free via the surjection argument. |
| 3.8 ★★ | (a)–(d) | (b) Continuity at $0$: $\lvert\sin(\pi\lvert x\rvert)\,x/\lvert x\rvert\rvert\le\pi\lvert x\rvert$ and $\cos(\pi\lvert x\rvert)\to1$. Injectivity on the open ball: $\cos(\pi r)$ determines $r=\lvert x\rvert\in[0,1)$, and then the first component determines $x/\lvert x\rvert$ when $r>0$. (d) The saturation of $U$ is $U\cup(-U)$. For Hausdorffness, use $\lvert u-v\rvert\ge\lvert x-y\rvert-2\varepsilon>0$ and $\lvert u+v\rvert\ge\lvert x+y\rvert-2\varepsilon>0$. $\mathbb{RP}^1\cong S^1$: $z^2=w^2$ iff $z=\pm w$. |
| 3.9 ★★ | (a)–(e) | (c) The preimage of $e$ in $X^{k-1}\sqcup\bigsqcup D^k$ is one open ball, and it is saturated. $\Phi(D^k)=\Phi(\overline{\mathring D^k})\subseteq\overline e$ by 1.3(a)(iv). In the Hausdorff case $\Phi(D^k)$ is compact, hence closed. (d) Torus: the induced map from $X^1\cup_\varphi I^2$ to $T$ is a continuous bijection from a compact space to a Hausdorff one ($T\cong S^1\times S^1$). Use a homeomorphism $I^2\cong D^2$, for example radial rescaling about the center. $\mathbb{RP}^n$: lines in the equator meet the closed upper hemisphere in two antipodal points, which matches $q$ on $S^{n-1}$. (e) In $[0,1]/(0,1)$, every open set containing $[0]$ meets $(0,1)$, so it contains $[(0,1)]$. |
| Exit 3 ★★ | (a)–(c) | (b) Countable choice: pick $a_n\in A\cap B(x,1/n)$. (c) If $x_n\to x$, the set $C=\{x_n:x_n\ne x\}$ is countable, so $\mathbb R\setminus C$ is an open neighborhood of $x$; hence eventually $x_n=x$. The closure of an uncountable set is $\mathbb R$. |

**Traps in ★ problems** (no entry is required, but a solutions agent may add short notes):
- **1.1(b):** the empty intersection convention puts $X$ in the topology.
- **1.5(b):** a greatest element $c$ has no successor, so use $(a,\to)$.
- **1.5(d):** in $[0,1)\cup\{2\}$, the point $2$ is isolated in the subspace topology but not in the order topology.
- **2.2(b):** a basic open set must be nonempty before changing a coordinate.
- **2.2(e):** for "$\supseteq$", a basic neighborhood of $x\in\prod\overline{A_i}$ meets $\prod A_i$ only after choosing points of $A_j$ in the unrestricted coordinates.
- **3.1(b):** $D$ meets every nonempty basic open set; the factors are nonempty.
- **3.4(a):** the separation lemma avoids choice, so mention this.
- **T2(d):** without given enumerations of $\mathbb Q$, use $A_n=\{m/n\}$ with the evident enumeration of $\mathbb Z$.

## 2. Changes to the outline

All the changes are recorded with reasons in ledger section 9. In brief:

1. Exits have the format `**Exit N [title] ★★**` with anchor `exit-N`.
2. The subspace topology and the basis of $X\times X$ are defined in Chapter 1.
3. Additions to Chapter 1: 1.1(d) (metric bases and subspaces), the Sorgenfrey line in 1.1(c), the pasting lemma in 1.3(c), and the arctan metric in 1.4(d).
4. Order topology (1.5): generalized to arbitrary total orders, so that $\mathbb R$ is covered, and part (d) on initial segments added.
5. T3(d) added.
6. 2.1(e) is the sequence version, with a pointer to 6.7(a).
7. Small additions to 2.2, 2.3 and 2.5.
8. **2.4(c): "state only" became a proof of the open case plus a Challenge part** (the CT 8.8(c) construction), so that no result is left unproved and uncited.
9. Additions to Chapter 3: 3.1(c) adds the converse; 3.2(c) and (d) add tools and test cases; 3.3 is proved for normed spaces and uses cubes for the axis-parallel version.
10. 3.6 is split into (a)–(f) and preceded by a Bridge.
11. 3.7(c) adds that $\mathbb R_\ell$ is not metrizable.
12. The parts of 3.9 are reordered so that compactness comes before the cell structures that use it.
13. Cross-references outside this file are plain text, not links.

## 3. Open questions

These are the same as ledger section 12:

1. Is the exit format acceptable?
2. Should 2.4(c) stay a Challenge part or become a Theorem (cited)?
3. First countability is defined in 3.7, and 4.5 (NF 1.5) defines a countable neighborhood base again. How should the two be reconciled?
4. Duplicated wording with Part II (1.6(c) and 6.5(c); 3.4 and NF 0.2) needs checking.
5. Where do part headings go?
6. Is $\varnothing$ connected?

**For editor I-3:**
- *NF provenance:* T1 = NF 0.4, T2 = NF 0.3, T3 = NF 0.5 (with a new part (d)), 1.5(a)–(b) = NF 0.6(a)–(b), 2.2(a)–(c) = NF 0.1(a)–(c), 3.4(a) = NF 0.2(a)–(c), 3.4(b) = NF 0.2(d), and 3.5(c) is the proof NF 4.10(a) points to. The NF 0 Checkpoint now follows T3.
- *Part II edits:* the "recall and compare" edits listed in the outline (4.5(c) becomes 7.5(c) → 3.5(a); 4.10(a) becomes 7.10(a) → 3.5(c); 6.1 becomes 9.1 → 3.5(b); "0.2" → 3.4) match these numbers. NF 4.9(c) asks for a traditional proof of "continuous maps from compact to Hausdorff spaces are closed", which is 3.4(c) here.

## 4. Checks run (style guide §10)

1. **Anchors and links:** the file has 30 anchors with no duplicates, and every internal link resolves.
2. **Numbering:** consecutive in each chapter (1.1–1.6, 2.1–2.5, 3.1–3.9), and every `problem-C-N` anchor matches its header. T1–T3 and Exits 1–3 are anchored.
3. **Stars:** every problem, toolkit problem and exit header has a star rating.
4. **Solutions coverage:** every ★★/★★★ problem, T3 and every exit is listed in §1 above.
5. **Cited theorems:** the only cited theorems are Zorn's lemma and the well-ordering theorem, both of which are in the outline's cited-theorems table. There is no "as an input" phrasing, and no "simply", "clearly" or "easy to see".
6. **Renumbering:** none was needed. Old NF numbers appear only in these notes and in the ledger, not in the book text.
7. **PDF rendering:** not run; that is for final assembly.
