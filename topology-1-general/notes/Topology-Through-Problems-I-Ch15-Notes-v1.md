# *Topology Through Problems, Volume I*: Chapter 15 notes (v1)

Session I-8 (drafting, Chapter 15. The Stone–Čech compactification), 2026-12-08. Chapter file: `chapters/Topology-Through-Problems-I-Ch15-v1.md`.

Summary: Problems 15.1–15.5 keep the outline's numbers, labels and stars; Exit 15 added (anchor `exit-15`, multi-part ★★, the shape of Exits 11–14). There is a Definitions paragraph, then a Worked example (three compactifications of $\mathbb N$), and a Bridge before the ★★★ Core problem 15.2 ("adjoin a function, and it extends"). Export E14 is drafted as 15.2 (bold) and 15.4(a)–(b) (bold), in a stronger form than required. No Theorem (cited). No problem was inserted or renumbered.

## 1. Solutions-needed list

Every problem and the exit are ★★ or ★★★, so each needs an entry. Intended routes and traps:

**15.1 (★★).**
- (a)(i) Uniqueness: the equalizer is closed (2.2(c)), and $c_1(X)$ is dense. Surjectivity: the image is compact, hence closed, and it contains the dense set $c_2(X)$. (ii) Net argument: a net $c_1(x_\alpha)\to y$ (4.2). If $g(y)=c_2(x)$, then $x_\alpha\to x$ because $c_2$ is an embedding, so $c_1(x_\alpha)\to c_1(x)$, and $y=c_1(x)$ because $Y_1$ is Hausdorff. "Onto" holds because $g$ is surjective and $g(c_1X)=c_2X$ is disjoint from the remainder of $Y_2$. The proof needs $Y_1$ Hausdorff in (ii), and $Y_2$ Hausdorff in (i). (iii) Mutual maps compose to the unique self-map under $X$, which is the identity. Extensions pull back along $g$.
- (b)(ii) $c(X)$ is open by the converse in 13.1(b). For the preimage of $X^*\setminus C$, use that $c(C)$ is compact, hence closed. (iii) The equivalences: compact remainder ⇔ $c(X)$ open; open ⇒ LCH by 13.1(b). Test: $\arctan(\mathbb Q)$ in $[-\pi/2,\pi/2]$. The remainder consists of the images of the irrationals together with $\pm\pi/2$; it is not closed, because rationals are limits of irrationals. (iv) If $X$ is compact, $c(X)$ is closed and dense, so $c(X)=Y$. $X$ is not dense in $X^*$.
- (c)(i) The restriction of the quotient map $e$ to the saturated open set $(0,1)$. By 13.2(b), $S^1$ is the one-point compactification $(0,1)^*$. By the remainder lemma, there is no map $S^1\to[0,1]$ under $(0,1)$: the one-point remainder cannot map onto two points. (ii) $(0,\sin\theta)$ is the limit of $s(t_k)$ with $t_k=1/(\theta+2\pi k)$. Since $s$ extends continuously to $(0,1]$, the only new point at $t=1$ is $(1,\sin1)$. (iii) $\sin(1/(1-t))$ has no limit at $1$, so it extends over none of the three.
- (d)(i) Every $f\in\mathcal F$ extends, as a projection. (ii) The single function $\tfrac12(1+\sin(1/t))$ is not injective, so $e_{\mathcal F}$ is not an embedding. (iii) Uniqueness of $h$ given $h\circ c$ follows by density. After reindexing, $j\circ c=e_{\mathcal F}$. $j(Y)$ is compact and contains $j(c(X))$ as a dense subset, so it is the closure.

**15.2 (★★★).** Bridge check: remainder $\{0\}\times[-1,1]\times\{\sin1\}\cup\{1\}\times\{\sin1\}\times[-1,1]$.
- (a) Use Tychonoff (9.3) and 2.2(e) for the cube, 11.7(b) for the embedding, and 2.1(c) for transitivity.
- (b) (iii) The key inclusion is $F'(\overline{e(X)})\subseteq\overline{j f(X)}\subseteq j(K)$, by 1.3(a)(iv). (iv) Uniqueness follows by density. Comparison with 9.9: the ultrafilter description gives the value at each point; the cube description gives it only as a coordinate of an abstract point.
- (c)(i) The standard two-way uniqueness argument. (iii) The surjection $E:Y\to\beta X$ is the key. Use $E(Y)\subseteq\overline{E(cX)}=\overline{e(X)}$, and $E(Y)$ is compact and contains $e(X)$. (iv) For noncompact LCH $X$: $\beta X\ge\dots\ge X^*$, so $X^*$ is the bottom and $\beta X$ is the top.
- (d) Naturality computation: $k\circ F\circ\beta h\circ e'=k\circ F\circ e\circ h$. The counit is a homeomorphism because $e_K(K)$ is compact and dense. On CT 5.9: completion is a reflection only for uniformly continuous maps, while here every continuous map extends, because $K$ is compact.
- (e)(i) Steps (b)(i)–(iv) never used that $e$ is injective or an embedding. (ii) $\mathbb R_K$: $e$ is injective because $C(\mathbb R,[0,1])\subseteq C(\mathbb R_K,[0,1])$ separates points. It is not an embedding, since a space embedded in a cube is c.r., and $\mathbb R_K$ is not regular (11.1(d)). For the two-point indiscrete space, all functions are constant, so $\beta X$ is a point. (iii) The factorization follows the text. Uniqueness holds because $e:X\to e(X)$ is surjective.

**15.3 (★★).**
- (a) is a recall with sources (9.6(b), 9.6(c), 9.7, 9.9).
- (b) $e(D)$ is discrete via the coordinates $\mathbf 1_{\{d\}}$. $P(e(d))(A)=\mathbf 1_A(d)=\chi_{\iota(d)}(A)$.
- (c)(i) Each coordinate $\pi_f\circ\Phi$ is a continuous extension of $f$, so it equals $\bar f$ by 9.9(c). (ii) The closed conditions pass to the closure. Upward closure: if $A\subseteq B$, then $p_{\mathbf 1_A}=p_{\mathbf 1_A}p_{\mathbf 1_B}$. $\Psi\Phi=1$ because $\bar{\mathbf 1}_A(\mathcal U)=1$ iff $A\in\mathcal U$, since $(\mathbf 1_A)_*\mathcal U$ is principal at $1$ or at $0$. A point is determined by its indicator coordinates because $\Phi$ is a bijection. (iii) $\overline{\iota(A)}=\widehat A$: the hat $\widehat A$ is closed and contains $\iota(A)$, and every basic neighborhood $\widehat B\ni\mathcal U$ with $A\in\mathcal U$ meets $\iota(A)$, since $A\cap B\ne\varnothing$. (iv) Expected table: Urysohn, and so DC, enters only in the cube route, for a general $K$. The ultrafilter route on the underlying set of $(0,1)$ produces $\beta$ of the discrete set.

**15.4 (★★).**
- (a) Isometry: $\{|F|\le M\}$ is closed. Surjectivity uses only $K=[a,b]$ (15.2(b)(i)), so the choice used is Zorn only. (iv) Images:
  - $[0,1]$: functions with end limits.
  - $S^1$: functions with equal end limits.
  - $Z\cong\mathbb N^*$: convergent sequences $c$.
  - $Y_2$: sequences whose even and odd subsequences both converge.
- (b) A special case of (a). For the inverse, the ultralimit identification goes through 15.3(c)(i). Compare with 9.11(b), which proved surjectivity from compactness of $\beta\mathbb N$.
- (c)(ii) $G=\sum F_i^2>0$, so $1/G$ is continuous. (iii) Distinct points of the cube differ in some coordinate. For a linear ring homomorphism $\varphi$: $\ker\varphi\subseteq M_p$ by (ii), and $F-\varphi(F)\in\ker\varphi$. Linearity is needed so that $\varphi(\lambda\cdot1)=\lambda$; this avoids proving that the only ring endomorphism of $\mathbb R$ is the identity. (iv) For nonprincipal $\mathcal U$, the maximal ideal is $\{x:\lim_{\mathcal U}x=0\}$, by (b) and 9.11(a). The ideal $c_0$ lies in the maximal ideal at $\mathcal U$ iff $\mathcal U$ is nonprincipal: for the principal ultrafilter $e_m$, $\mathbf 1_{\{m\}}\in c_0$ is not in the ideal; for nonprincipal $\mathcal U$, cofinite sets belong to $\mathcal U$.
- (d)(i) $L(x)=L(S^mx)\ge\inf_{n>m}x_n$ by positivity; take the sup over $m$, and use $-x$ for the upper bound. (ii) $Sx=1-x$, $x^2=x$. Ultralimits are multiplicative, so they are not Banach limits. Directly: $\lim_{\mathcal U}x\in\{0,1\}$. (iii) The question asks only why the telescoping bound $2\Vert x\Vert/n$ suffices: for a nonprincipal $\mathcal U$, $\lim_{\mathcal U}$ of a null sequence is $0$. For principal $\mathcal U$ it fails, because $\lim_{\mathcal U}$ is evaluation at one $n$. Do not prove existence of Banach limits in full; Analysis Book III owns that proof.

**15.5 (★★).**
- (a) Two proofs. (ii) If $e(\mathbb N)=\beta\mathbb N$, then $\mathbb N$ would be compact. Infinite remainder: the sets $A_k=\{2^{k-1}(2m-1)\}$ partition $\mathbb N$. To get a nonprincipal ultrafilter containing $A_k$, extend the filter of cofinite subsets of $A_k$ (as a filter base on $\mathbb N$) by 8.3(a).
- (b)(i) Take $A$, $B$ as the even- and odd-indexed terms. The hats are disjoint (9.6(a)) and open. (ii) Finite sets are closed. The injective subsequence is taken greedily.
- (c) Uses 3.6(c), which is choice-free. Not second countable: by 12.3(a), since it is compact Hausdorff and not metrizable.
- (d) Through 4.5(b); the limit would equal some $n\ne p$, a contradiction.
- (e)(i) Piecewise linear $g$. Second proof: by 15.2(c)(iii), the closure of $e(\mathbb N)$ in $\beta\mathbb R$ is a Hausdorff compactification of $\mathbb N$ (since $e|_{\mathbb N}$ is an embedding) over which every $[0,1]$-valued function extends. (ii) Take an injective subsequence. A point that is a limit of infinitely many terms would give a convergent subsequence, so the range is closed and discrete. Apply Tietze (11.6(b), choice-free for metric spaces, 11.6(e)) to the alternating function on the range.
- (f)(ii) Density: around the finitely many prescribed points, choose disjoint rational intervals and take the union of those where the prescribed value is $1$. (iii) $F$ is onto. An injection back needs choice. Then apply Schröder–Bernstein. For the remainder: $2^{\mathfrak c}=\aleph_0+|\text{remainder}|$ forces $|\text{remainder}|=2^{\mathfrak c}$. (iv) In a T1 second countable space, $y\mapsto\{n:y\in B_n\}$ is injective; with Cantor this gives $\mathfrak c<2^{\mathfrak c}$. The counting proof also shows that $\beta\mathbb N$ is not a continuous image of a compact metric space. One route: such an image is metrizable by 12.3(b), hence has at most $\mathfrak c$ points. Another: an image of a set of size at most $\mathfrak c$ has size at most $\mathfrak c$ (with choice).

**Exit 15 (★★).**
- (a) $\operatorname{disc}\dashv$ forget; compose with 15.2(d) (CT 5.7). CT 12.15(a) (the cube) is 15.3(b); CT 12.15(b) (the monad) is 15.3(a).
- (b)(i) Limits in CHaus. (ii) The injection into $\mathcal P(\mathcal P(D))$ uses Hausdorff and density. The solution set is indexed by compact Hausdorff topologies on subsets of a fixed set of size $2^{2^{|X|}}$.
- (c) Expected answer: the adjoint functor theorem (and the free-algebra route) give the adjoint "for free". The cube construction gives it only after a hand proof of the extension property. $[0,1]$ is a cogenerator: this is the special adjoint functor theorem in miniature. None of the routes exhibits a point of the remainder without Zorn.
- (d) A pointer only.

**Traps.**
- The notation $\mathbb N^*$ means the one-point compactification (13.2). Do not use it for the remainder.
- The definition of compactification in Ch. 15 does not require Hausdorff.
- In 15.1(a)(ii), the Hausdorff property of $Y_1$ is essential.

## 2. Exports

| Export | Exact statement as proved | Problem | Hypotheses used | Consumed by |
|---|---|---|---|---|
| E14 (first half) | For Tychonoff $X$, the closure $\beta X$ of $e(X)$ in $[0,1]^{C(X,[0,1])}$ is a Hausdorff compactification; every continuous map into a compact Hausdorff space extends uniquely; unique up to a unique homeomorphism under $X$; largest Hausdorff compactification; $\beta\dashv$ inclusion $\mathbf{CHaus}\to\mathbf{Tych}$ (and, for all spaces, $\beta\dashv$ inclusion $\mathbf{CHaus}\to\mathbf{Top}$) | **15.2** (lead), 15.2(c), (d), (e) | Tychonoff (for $e$ to be an embedding only); Zorn via 9.3; DC via 11.4 for general targets $K$ | III.14 |
| E14 (second half) | Restriction $C(\beta X)\to C_b(X)$ is an isometric, order-preserving, $\mathbb R$-linear ring isomorphism; in particular $C(\beta\mathbb N)\cong\ell^\infty$ as rings | **15.4(a)**, **15.4(b)** | Tychonoff; Zorn only | III.14 |

Stronger than required (E14 asks for existence for Tychonoff spaces and the ring isomorphism).

## 3. Changes to the outline (also in the ledger, §9, rows I-8)

- Compactifications are defined without the Hausdorff property, and Hausdorff compactifications are named separately. Remainder, maps under $X$, the order and equivalence are defined. A Worked example and a Bridge were added.
- 15.1: adds the remainder lemma, the LCH ⇔ open characterization, the sine-curve compactification $\Sigma$, and a new part (d) (compactifications from families of functions).
- 15.2: adds maximality, the test "every $[0,1]$-valued function extends", the counit, and a new part (e) (every space; the Tychonoff reflection).
- 15.3: the identification is made explicit through indicator coordinates, linked to 9.8.
- 15.4: the isomorphism is isometric, order-preserving and linear; part (c) on maximal ideals is new; (d) keeps "state only" for the existence of Banach limits but adds provable parts.
- 15.5: (e) is made precise and generalized (βX metrizable iff X compact metrizable); parts (d) and (f) (*Harder.*, $|\beta\mathbb N|=2^{\mathfrak c}$) are new.
- Exit 15 is multi-part.

## 4. Open questions for the author

1. Is it acceptable to define compactifications without the Hausdorff property (so that $X^*$ counts as one for noncompact $X$)?
2. 15.4(d)(iii) (Banach limits, Riesz–Markov) and 15.3(c)(iv) (Gillman–Jerison) are pointers only and are not cited theorems; this is the same convention as I-6 and I-7. Should Gillman–Jerison be added to Further reading?
3. Keep the additions beyond the outline: 15.4(c) (maximal ideals) and 15.5(f) (cardinality)?
4. The Exit shape (multi-part ★★), as for Exits 11–14.

## 5. Checks run (style guide §10)

1. Links: every `](#…)` link in the chapter resolves in the union of the Part I–II file and the Ch. 11–15 files. There are no duplicate anchors.
2. Numbering: 15.1–15.5 are consecutive, plus Exit 15. Anchors `problem-15-1` … `problem-15-5` and `exit-15` match the headers.
3. Stars: all six headers carry a star rating.
4. Solutions-needed: every problem and the exit are listed above.
5. No Theorem (cited) is introduced. The unproved pointers (Analysis Books III–IV, Gillman–Jerison) are explicitly marked as unused statements.
6. No renumbering, so no old numbers needed updating. The plain-text references in Chapters 9, 11–14 to 15.x now have targets (ledger §7).
7. "simply", "clearly" and "easy to see": none. PDF rendering is left to final assembly.
