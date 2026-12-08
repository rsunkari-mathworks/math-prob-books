# *Category Theory Through Problems*: changes in v4 and solutions affected

v4 applies the six independent reviews of v3 (R1–R6, 129 findings). **No problem was renumbered**: every v3 problem number, part letter and anchor is still valid. New material went in as lettered parts or as added sentences inside existing parts, plus one unnumbered **Background** paragraph (anchor `prep-pasting`, before 2.8). One new lettered part was added: **(e)** of the prerequisite "the sheaf property on basic opens" (12D).

Label and star changes (no renumbering):
- 11.6 is now **[Core: density]** (was Extension).
- Metric-spaces prerequisite: ★ → ★★.
- Vector-bundles prerequisite and differential-forms prerequisite: ★★ → ★★★.
- Partitions-of-unity prerequisite: now tagged **(Challenge ★★★)**.

**Decision counts:** 116 accepted, 12 accepted with modification, 1 rejected (129 in total).

Checks (style guide §10, items 1–3, 5–7):
1. Links and anchors: 208 anchors, no duplicates, no broken links.
2. Numbering: problem numbers are consecutive in every chapter, and every `problem-C-N` anchor matches its header (138 numbered problems).
3. Stars: every problem header has a star rating.
5. No "as an input" phrasing. The one silently used result found by the reviews, the fundamental theorem of algebra, is now a **Theorem (cited)** and has a row in the Cited theorems table.
6. Nothing was renumbered. Every new part reference (for example 4.2(c), 4.6(c), 11.3(a), 12.19(b)) points to an existing part.
7. I rendered and inspected 26 sample book pages, among them every page that changed, plus the new workbook pages. Headers, lists, math and stars render correctly, and chapters and sub-topics start on fresh pages.

Build: `Category-Theory-Through-Problems-v4.pdf` (90 pages) and `Category-Theory-Through-Problems-Workbook-v4.pdf` (249 pages), built with `shared/build.py` and pandoc/XeLaTeX as in style guide §9, date "Fourth edition, December 2026".

---

## Findings and decisions

A = accepted, M = accepted with modification, R = rejected. "Sol." means the finding concerns only the solutions file; the book is unchanged and the item is listed under *Solutions affected*.

### R1 (front matter, toolkit, Chapters 1–4)

| ID | Decision | Reason / what changed |
|---|---|---|
| R1-01 | A | 12H needs 12B. Galois route is now "1–5, 7, then 12G, 12B, and 12H (12H needs 12B, which needs only 2.8, 4.1–4.3, and the metric-space prerequisite)". |
| R1-02 | A | Smooth-manifolds route now includes "Chapter 9 through 9.4" (merged with R6-25 and R6-06). |
| R1-03 | M | Algebraic-topology route rewritten: 4.2(e) needs the compactness prerequisite (a)–(c) and Urysohn (c); 10.1–10.3 and 10.8 with the dimension-shifting prerequisite; 11.1, 11.2, 11.6–11.8. Wording differs slightly from the proposal. |
| R1-04 | A | Reading-routes paragraph: "11.5 needs Chapter 9, and 11.8 uses the Chapter 9 exit; the rest of Chapter 11 does not need Chapter 9." |
| R1-05 | A | Two proofs route now lists 12.28 and 12.31 ("need the 12I prerequisite problems"); 17 problems. The style guide's count of 15 is stale (see *Style-guide housekeeping*). |
| R1-06 | M | Introduction reworded as R2-02 proposed: "Some comparisons (Maschke's theorem in the Two proofs problem 6.4, and the discussion of the snake lemma in 6.6(d))…". 6.6 is not relabeled. |
| R1-07 | A | Contents entry 1 now matches the chapter heading: "Categories, actions, and what maps remember". |
| R1-08 | A | Algebra-and-exactness route: "after Chapters 1–2, take 3–6, 8–10, and 12D". |
| R1-09 | A | 1.15(b) now compares with "1.13 and 1.14" (1.12 proves balance, so it has no failure to compare). |
| R1-10 | A | 2.8 preamble now defines $\beta\alpha$ ("$\alpha$ first, then $\beta$") and $[\beta][\alpha]$. 2.8(b) now also asks for the unit laws, with a $\phi$ constant on half the interval. |
| R1-11 | M | Added an unnumbered **Background: products with an interval, disks, and gluing** before 2.8 (anchor `prep-pasting`). It defines $D^n$ and $S^{n-1}$, states the product topology with a forward pointer, notes that $k\times1_{[0,1]}$ is continuous, and gives the pasting lemma with its one-line check. The usual topology of $\mathbb R^n$ and its subspaces went into the continuity prerequisite of Chapter 1, which also covers 1.13(c). Added a Prerequisite-index row. I used a Background paragraph rather than a new prerequisite part, to keep the solutions load small. |
| R1-12 | A | 2.9(a): the quotient of a category by a congruence, stated as in 2.1(b), and the pasting lemma for transitivity. 2.9(b) adds "(compare 2.1(c))". |
| R1-13 | A | 2.9(e) adds "(Use 2.5(c) to check that composition is well defined on natural-isomorphism classes of functors.)" |
| R1-14 | R | Kept 2.9 at ★★. Each part needs one idea, and v4 supplies the pasting lemma and the quotient construction, so the parts are lighter than in v3. |
| R1-15 | A | Checked: for a presheaf, $(1\downarrow P)$ has reversed arrows. 3.2(d) now reads "$(1\downarrow F)$ … and the second as $(1\downarrow P)^{op}$", with a pointer to 11.6(a). 3.2(a) and (c) now name $\operatorname{el}F$ and $\operatorname{el}P$ (also R5-20). |
| R1-16 | A | 3.7(c): "prove $R\otimes_RN\cong N$, by showing that both represent bilinear maps $R\times N\to P$". |
| R1-17 | A | The polynomial prerequisite now defines integral domain, irreducible, prime, UFD and fraction field. (c) says irreducibles in $K[x]$ are prime by the division algorithm and Bézout. (e) adds "$\det$ is irreducible, hence prime". |
| R1-18 | A | The Chapter 3 Definitions now define $!:X\to1$, products $A\times B$ and the pairing $\langle f,g\rangle$, with a note that 3.10(b) needs only this. |
| R1-19 | A | 4.2(e) now gives the explicit bijection $D^n/S^{n-1}\to S^n$, and names all three compactness facts with links: prep-compact (a)–(c) and Urysohn (c). Added a Prerequisite-index row for compact-to-Hausdorff bijections. |
| R1-20 | M | 4.2(e) now defines the wedge as a pushout and asks for the homeomorphism with $S^1\times S^1$. The attaching loop is written $b^{-1}a^{-1}ba$, the book's right-to-left form of "$a,b,a^{-1},b^{-1}$". |
| R1-21 | A | 4.6(c): "the comparison $V^G\hookrightarrow V\twoheadrightarrow V_G$ (inclusion followed by projection)". |
| R1-22 | A | 4.9(c): "Which parts of (b) carry over without change to rings, modules, and monoids, and which parts of (a) would have to be redone for each?" |
| R1-23 | A | Sol. only: entries for the cosets prerequisite and for 4.2(a)–(c). |

### R2 (Chapters 5–7)

| ID | Decision | Reason / what changed |
|---|---|---|
| R2-01 | A | Verified the counterexample $\{1\pm\sqrt2\}$. Galois prerequisite (d) now takes "the product of the *distinct* polynomials among these … distinct orbits are disjoint, so the product still has distinct roots". |
| R2-02 | A | See R1-06. Style guide §1 should get the same edit (see *Style-guide housekeeping*). |
| R2-03 | A | 5.1(d) now describes the closure, gives the argument for the first claim (constant on the graph, hence on its closure by 1.13(c)), and guides the second claim (last time $t_0$ on the segment, oscillation of $\sin(1/x)$). |
| R2-04 | A | The Nullstellensatz prerequisite (b) now has an inline **Theorem (cited)** for the fundamental theorem of algebra, with a row in the Cited theorems table ("Nullstellensatz prerequisite (b); 12.2(c)"). Merged with R5-16. |
| R2-05 | M | Artin (d) adds the parenthesis that finiteness of $\operatorname{Aut}(L/K)$ is not yet known, and points to the $L$-independence argument (the solution's route). I gave only that route, not both. |
| R2-06 | A | 5.6(c): "mutually inverse maps, up to $\sim$, between the elements of the form $Rb$ and those of the form $La$; on posets these are inverse bijections". |
| R2-07 | A | 5.7(b): "the unique one compatible with the units of the two adjunctions to $\operatorname{Res}^T_R$", with the remark that its negative is another natural isomorphism. |
| R2-08 | A | The metric prerequisite now says $d\ge0$, zero exactly on the diagonal, and defines open balls, the metric topology and the Hausdorff property. |
| R2-09 | A | The 6.4 preamble now defines irreducible and semisimple representations. |
| R2-10 | A | Field prerequisite (b): definition of a maximal ideal; prove that $R/\mathfrak m$ is a field iff $\mathfrak m$ is maximal, and that $(m)$ is maximal iff $m$ is irreducible in a PID. |
| R2-11 | A | 6.3(e): reduce to preservation of injections by 5.3(c) (natural in $M$) and right exactness. |
| R2-12 | A | 7.2(b) states $\eta_X(x)=(1,x)$ and $\mu_X(g,(h,x))=(gh,x)$. |
| R2-13 | M | 7.6(c) now asks for $x+_1y=x$ and $x+_\lambda x=x$ (unit law), and for the associativity identity $(x+_\lambda y)+_\mu z=x+_{\lambda\mu}(y+_\nu z)$ with $\nu=\mu(1-\lambda)/(1-\lambda\mu)$ (checked). This is a law that genuinely uses the algebra associativity; the proposed symmetry law holds by definition. |
| R2-14 | A | The Chapter 5 Definitions explain the book's use of "mate" (adjunct, transpose) and the different usage in the literature. |
| R2-15 | A | Metric prerequisite raised to ★★. |

### R3 (Chapters 8–11)

| ID | Decision | Reason / what changed |
|---|---|---|
| R3-01 | A | Verified: (a) uses only the exponent $I$. 8.9(d) is rewritten: (a) is already $\Sigma\dashv\Omega$ on all pointed spaces, and what needs 8.8(e) is an arbitrary exponent $A$ (e.g. $\mathbb Q$, by 8.8(c)) and the homeomorphism of mapping spaces. |
| R3-02 | A | 8.1(e) now asks for forward steps, the rank $r(u\otimes v)=r(u)+r(v)+\lvert u\rvert-1$ (checked: $\alpha_{X,Y,Z}$ lowers $r$ by $\lvert X\rvert$), and induction on rank. It names three cases (disjoint subwords, nested, overlapping) and adds a final step for composites that include inverses. |
| R3-03 | A | Sol. only: the rank in the 8.1(e) outline is ill-defined. |
| R3-04 | A | Verified the types. 8.4(d) now asks for $V^*\otimes-\dashv V\otimes-$ with unit $\mathrm{coev}\otimes1$ and counit $\mathrm{ev}\otimes1$, and then $V\otimes-\dashv V^*\otimes-$ via $\sigma$. |
| R3-05 | A | 8.8(d) now defines compactness (with a link to prep-compact) and local compactness as "every neighborhood contains a compact neighborhood". |
| R3-06 | A | 8.8(d) gains the two key steps: the open set $\{g:g(K)\subseteq U\}\times\operatorname{int}K$, and the tube argument together with uncurrying as evaluation composed with $g\times1_X$. |
| R3-07 | A | 8.8(e): "the analogue of (d), with the compactly generated product and mapping space". |
| R3-08 | A | 8.9(c): identify maps out of $\Sigma^2W$ with maps out of $W\times I^2$ using (b) and composites of quotient maps; check continuity after uncurrying, using the pasting lemma. |
| R3-09 | A | Baer's criterion now uses left ideals. |
| R3-10 | A | 10.8(b): show the $P_n$ are free, with basis $(1,g_1,\ldots,g_n)$. |
| R3-11 | A | Verified: $g_{i-1}^{-1}g_i$ gives a functor to $BG^{op}$. 10.8(e) now gives the quotient map $(g_1^{-1}g_0,\ldots,g_n^{-1}g_{n-1})$ and the $BG^{op}\cong BG$ remark. |
| R3-12 | A | 11.8(b): "compatible with every monotone $\theta:[m]\to[n]$ (in particular with faces and degeneracies)". |
| R3-13 | A | Chapter 9 core path: "These are needed for 11.5, which gives an alternate construction of the Kan extension of 11.2." |
| R3-14 | A | 11.6 relabeled **[Core: density]**. |
| R3-15 | A | 11.6(c): $y$ is dense by Yoneda; the Kan-extension statement is deduced from (b). |
| R3-16 | A | Notation index: new row "$\Delta$, $[n]$: simplex category (Chapter 9 exit)"; the 4.10 row now reads "diagonal (constant-diagram functor)". Merged with R5-19. |
| R3-17 | A | 9.2(c): "For a filtered diagram". |
| R3-18 | A | Sol. only: 11.6, 11.7, 10.7(c), 11.2(c) (Ran). |

### R4 (12A–12E)

| ID | Decision | Reason / what changed |
|---|---|---|
| R4-01 | M | Verified the unit argument. Part (d) of the 12D sheaf-property prerequisite now first asks for primes of $A_g$ versus primes of $A$ avoiding $g$ ($D(g)\cong\operatorname{Spec}A_g$), and for "$D(f)\subseteq D(g)\Rightarrow g/1$ is a unit in $A_f$", hence well-defined restrictions; then it repeats (c). This went into (d) because the style does not allow a "(d′)". The 12D introduction now says the prerequisite proves that the restrictions exist. |
| R4-02 | A | 12.15(b): check that every ultrafilter $\mathcal W$ on $\beta X$ converges to $\mu_X(\mathcal W)$, so $\mu_X$ is the limit map of the $\widehat A$-topology. |
| R4-03 | A | 12.6(a): "taking the constant path at $x$ itself". |
| R4-04 | A | The 12D introduction defines locally ringed spaces, their morphisms, and schemes. |
| R4-05 | A | 12.6(b) is restated as a pushout in groups (free product with amalgamation), with existence and uniqueness separated (generation by subdividing loops). |
| R4-06 | A | New part **(e)** of the 12D sheaf-property prerequisite: arbitrary covers by basic opens, via (b) and the injectivity in (c). |
| R4-07 | A | 12.9(c) starts by showing that $A_{\mathfrak p}$ is local with maximal ideal $\mathfrak pA_{\mathfrak p}$. |
| R4-08 | A | Cited statement: "(its stalks are computed in 12.9(b))" replaces "with stalks $A_{\mathfrak p}$". |
| R4-09 | A | 12.10 has a lead line: "Let $A\to B$ and $A\to C$ be maps of commutative rings…". |
| R4-10 | A | 12.11(a) defines the fiber as the fiber product with $\operatorname{Spec}k\to\operatorname{Spec}k[t]$, $t\mapsto0$. |
| R4-11 | A | The 12B Prerequisites line adds the metric-space prerequisite, the product topology, and $\pi_1(X,x)$ from the homotopy-groups prerequisite. |
| R4-12 | A | The 12E Prerequisites line adds compactness from 12B, and closure and Hausdorffness from the Chapter 1 prerequisite. |
| R4-13 | A | Lebesgue lemma (d): a positive lower bound from compactness of $f(X)\subseteq(0,\infty)$, with no extreme-value theorem. |
| R4-14 | A | 12.5(a) says "endpoint-fixed"; 12.5(b) notes that the vertical sides are constant, so they map to identities. |
| R4-15 | A | 12.6(c) adds stereographic projection, straight-line homotopies, and "check that $U\cap V$ is path connected". |
| R4-16 | A | Urysohn (b): "(with $\inf\varnothing=1$)". |
| R4-17 | A | 12.12(a) now cites part (c) of the ultrafilter prerequisite ("note that…"); the letter is kept. |
| R4-18 | A | 12.2(d): "use reciprocity to deduce that the kernel has a one-dimensional space of $H$-invariants". |
| R4-19 | A | 12.7(c): "identity restrictions between nonempty opens". |
| R4-20 | M | "$D(f)\cap D(g)=D(fg)$, so these form a basis" is now a one-line check in the 12D introduction. 12.9(a) is left as it was (it now repeats that check). |
| R4-21 | A | Sol. only: 12.2(c),(d). |
| R4-22 | A | Sol. only: 12.8(b). |
| R4-23 | A | Sol. only: 12.10(c). |
| R4-24 | A | Sol. only: 12.14(a),(b),(d). |
| R4-25 | A | Sol. only: the 12.15 Comparison (every space versus Tychonoff spaces). |
| R4-26 | M | I could not verify the section numbers. Vakil is now cited by chapter ("Ch. 2, 4 and 6"; "Ch. 6" in 12.10(c)), and the Cited theorems row matches. |

### R5 (12F–12H, back matter)

| ID | Decision | Reason / what changed |
|---|---|---|
| R5-01 | A | Verified: with $gf$ = "first $f$", a covariant functor on $\Pi_1$ gives a left action, and the fiber of $\widetilde X$ carries the left regular action. 12H now uses **left** $\pi_1$-sets throughout. The 12H preamble states the convention. In 12.22(c) the action is left (with the 2.3 reason). Universal-cover prerequisite (d) is now the free **right** deck action $[\gamma]\cdot g=[\gamma g]$. 12.24(a) uses the left regular action, which commutes with the deck action. 12.24(b) constructs $\widetilde X\times_GS$ from $(\tilde xg,s)\sim(\tilde x,gs)$ for left $S$ (checked: the fiber action is $s\mapsto\delta s$). 12.24(c) is about left $G$-sets; 12.24(d) compares $\widetilde X\times_GS$ with $k[G]\otimes_{k[H]}V$. |
| R5-02 | A | 12.18(b) adds "for finite sets $X,Y$" and the remark about infinite $Y$. |
| R5-03 | A | 12H standing assumption: base spaces are path connected and locally path connected; covering spaces need not be connected. |
| R5-04 | A | Sol. only: new entry for the van Kampen prerequisite with several base points. |
| R5-05 | A | 12.23(d) gives $r(x)=x+t(x)(x-f(x))$ with $t(x)\ge0$ the larger root, continuity by the quadratic formula, and $r=1$ on $S^1$ (checked). $D^n$ is now defined in the Background before 2.8 and linked from here. |
| R5-06 | A | Verified the $C_5$ computation ($\psi^4=\psi$). 12.20(c): naturality cannot even be stated; prove the substitute (no isomorphisms compatible with all automorphisms; test $C_5$ with $a\mapsto a^2$). |
| R5-07 | A | Sol. only: the 12.20 Comparison (the counting step does not survive). |
| R5-08 | A | 12.21(c) points to $\lvert\widehat A\rvert=\lvert A\rvert$ (12.19(b)) or to 12.20. |
| R5-09 | A | 12.17(b) uses $\mathbb Z[\pi_0(X)]$ with $\pi_0$ from 2.9; 12.17(c) adds "compare 2.9(b)". |
| R5-10 | A | 12F Prerequisites: "Problems 2.9 and 10.1; 12.16(c) and 12.17(b) compare with 10.8 and 4.6." |
| R5-11 | A | 12G Prerequisites add the ultrafilter-lemma prerequisite and compactness for 12.18(d). |
| R5-12 | A | 12.18(d): "repeating the proof of the ultrafilter lemma, including its part (c), for filters in $B$". |
| R5-13 | A | 12H Prerequisites add 1.11 and 2.6. 12.23(d) now says "a functor preserves the equation $ri=1$, so it sends split monos to split monos (compare 1.11)". |
| R5-14 | M | Covering prerequisite (a): "$n\ne0$" (negative $n$ also gives coverings, so "$n\ge1$" was too narrow). (b) cites connectedness of $[0,1]$ via the supremum argument of prep-compact (a). |
| R5-15 | A | Universal-cover prerequisite (e) defines a graph as a space built from vertices by attaching 1-cells (4.2(e)). |
| R5-16 | A | See R2-04 (Cited theorems row). |
| R5-17 | A | Nullstellensatz row: "Nullstellensatz prerequisite (d); the comparison in 5.8(d) needs only $k=\mathbb C$, which is proved". CGWH row: "8.8(e), 8.9(d)". |
| R5-18 | A | Pattern atlas: added 4.2(e) and 11.8(b) to *Colimits as gluing*; 2.9(b), 12.16(b) and 12.22(a) to *Functoriality as a theorem*; the last row renamed *Retractions, and functors applied to them*. |
| R5-19 | A | Notation index: $\Delta$/$[n]$ row; the $\Delta^n,\Delta^\bullet$ row now reads "standard simplex (defined in 12F), as a functor on $\Delta$". |
| R5-20 | A | (i) $\operatorname{el}F$ introduced in 3.2; $\operatorname{Coind}$ defined in the 5.4 preamble; $y$ named in 3.5(c), with $\widehat A$ (presheaves) indexed at 11.6. (ii) Notation index reordered by first appearance. (iii) Added rows: $D^n,S^{n-1}$; $1,!,A\times B,\langle f,g\rangle$; $C(X,Z)$; $\operatorname{At}B,S(B),U_b$; $\deg$; $\widetilde X$; $\widetilde X\times_GS$; $N(H)$ (now defined in 12.25(a)); Čech notation. |

### R6 (12I)

| ID | Decision | Reason / what changed |
|---|---|---|
| R6-01 | A | Recomputed both form types: with $dt$ on the left, $1-\pi^*s^*=dK+Kd$. Poincaré prerequisite (b) is corrected, with a note on the Bott–Tu convention. |
| R6-02 | A | Verified the counterexample $(x^3,0)$, $t^{1/3}$. IFT (d) corollary now requires $DF$ injective at every point, specifies the domain of $g$, and gives the counterexample. |
| R6-03 | A | 12.30(e) now defines Čech cochains, the differential and $\check H^p(\mathcal U,-)$ for a fixed cover, exactness of sheaves (on stalks), and "fine". |
| R6-04 | M | 12.30(e) is rewritten as the guided splitting argument: $0\to\mathcal Z^q\to\Omega^q\to\mathcal Z^{q+1}\to0$, exact on Čech cochains of a good cover. Fineness gives $\check H^p(\mathcal Z^q)\cong\check H^{p-1}(\mathcal Z^{q+1})$ for $p\ge2$ and $\check H^1(\mathcal Z^q)\cong H^{q+1}_{dR}$ (checked), and induction gives $H^p_{dR}(M)\cong\check H^p(\mathcal U,\underline{\mathbb R})$. The hypothesis is now "intersections diffeomorphic to star-shaped open sets"; existence of such covers is stated as not proved. |
| R6-05 | A | 12.26(c) defines morphisms $(f,f^\#)$, asks to show that $\mathbb R$-algebra maps $C^\infty_{N,q}\to\mathbb R$ are evaluation at $q$, and deduces $f^\#=f^*$ (option (ii)). |
| R6-06 | A | The 12I Prerequisites line adds 9.4, prep-compact, Urysohn (c), 1.16–1.17, and the comparisons with 12D and 12.11. |
| R6-07 | A | 12.31(c) guides the extension of $\int_\gamma$ to continuous loops: local primitives along a Lebesgue subdivision, as in 12.4, and grid homotopy invariance, as in 12.5. |
| R6-08 | A | Forms prerequisite (c) defines $\varphi^*$, asks for its three properties, gives the computation on $f\,dx_I$, and defines forms on manifolds by compatible chart families (or sections of $\Lambda^kT^*M$). |
| R6-09 | A | Forms prerequisite (d): invariance under increasing reparametrization, and a sign change under $t\mapsto1-t$. |
| R6-10 | A | Partitions of unity (a): concentric balls $B_p\subset B'_p$, and why the bumps extend by $0$ (compact subsets of a Hausdorff space are closed). |
| R6-11 | A | Partitions of unity (b): a countable basis of coordinate balls with compact closures; $K_0=K_{-1}=\varnothing$. |
| R6-12 | A | Manifold prerequisite (b): $O(n)=F^{-1}(I)$ with $F:M_n\to\operatorname{Sym}_n$, and $H=AS/2$ (checked). |
| R6-13 | A | IFT (c): shrink the ball so that $\|DF-I\|\le\frac12$. |
| R6-14 | A | IFT (b): operator norm, and $\lvert\int v\rvert\le\int\lvert v\rvert$ by pairing. |
| R6-15 | A | Vector bundles (a): smooth cocycle on a countable cover; check that the glued space is Hausdorff and second countable. |
| R6-16 | A | Sol. only: vector bundles (d), frame of the kernel. |
| R6-17 | A | 12.30(d): base case $S^0$; the smooth homotopy $H(x,t)=(1-g(t))x+g(t)x/\lvert x\rvert$ on $\mathbb R^n\setminus\{0\}$. |
| R6-18 | A | 12.30(c) states both maps of the sequence and the extension-by-zero question. |
| R6-19 | A | Chart compatibility now requires both transition maps to be smooth. |
| R6-20 | A | The vector-bundle prerequisite defines "bundle map over $f$" and the category of bundles over $M$. |
| R6-21 | A | Sol. only: forms (c), the computation on $f\,dx_I$. The book statement now also guides it (R6-08). |
| R6-22 | A | Sol. only: the 12.28 Comparison (smooth maps compose). |
| R6-23 | A | Sol. only: 12.30(e), which must follow the new guided argument and must not contain the anchor link. |
| R6-24 | M | 12.30(e)'s cited theorem now reads "singular cohomology with real coefficients (the dual of the singular chains of 12F…; Warner works with smooth singular simplices)". "Warner, 5.36" could not be verified, so the book and the table now cite "Warner, Ch. 5". |
| R6-25 | A | See R1-02 and R6-06. |
| R6-26 | A | Partitions of unity tagged (Challenge ★★★). The book now matches the style guide's example list. |
| R6-27 | A | Vector bundles and differential forms raised to ★★★ (both gained material in v4). |

---

## Suggestions (applied or skipped)

**Applied:**
- R1 sugg. 1: the Background before 2.8 (R1-11).
- R1 sugg. 2: 2.9(c) now asks also that $D^n$ is isomorphic to a point in $h\mathbf{Top}$.
- R2 sugg. 1: 5.8(c) now asks, for normal $H$, that restriction $G\to\operatorname{Aut}(E/K)$ is surjective with kernel $H$, so that $E/K$ is Galois with group $G/H$. This was put in (c), not in a new (e), so that the Compare part stays last.
- R2 sugg. 3: 6.4(c) adds "(the comparison of 4.6(c))".
- R2 sugg. 4: 5.1(d) adds a *(Discussion.)* clause: the discrete functor has no left adjoint on all of $\mathbf{Top}$, because it does not preserve products.
- R2 sugg. 5: 7.6(d) adds that the algebra maps are the maps preserving arbitrary joins.
- R3 sugg. (8.7(b)): two operations with possibly different units; prove that the units coincide.
- R3 sugg. (8.9): "write $I=[0,1]$ (not the monoidal unit)".
- R4 sugg. 1: the 12D introduction cites "morphisms $T\to\operatorname{Spec}A$ ↔ ring maps $A\to\mathcal O_T(T)$", and 12.10(c) offers it as a second route.
- R4 sugg. 2: 12.1(b),(c) point to 11.3(a) and 11.3(b),(d).
- R4 sugg. 3: 12.6(c) points forward to the several-base-point prerequisite.
- R4 sugg. 5: 12.11(c) points forward to 12.28(c).
- R5 sugg. (12.18(d)): adds that $S(\mathcal P(Y))$ is $\beta Y$ of 12.15(b).
- R5 sugg. (12.25(a)): defines $N(H)$ and notes the anti-isomorphism.
- R5 sugg. (Further reading): 12G references (Serre; Terras).
- R6 sugg. 3: Pattern atlas adds Mayer–Vietoris 12.30(c) to *Limits as compatible data*, and a new row *Acyclic resolutions and dimension shifting*.
- R6 sugg. 6: the 12I conventions state that chart coordinate functions are smooth.

**Skipped:**
- R1 sugg. 3: 1.7 to ★. Part (b) uses the topology prerequisite; ★★ is defensible.
- R1 sugg. 4: style-guide housekeeping. Not this agent's file; listed below.
- R1 sugg. 5 and 7: solutions only; listed below.
- R1 sugg. 6: pointing Exit 2 to 2.7 would give the answer away.
- R2 sugg. 2: 5.8(c) equivariance clause. The title already signals it.
- R2 sugg. 6: hint in 5.5(d). The part is exploratory, and the Pattern atlas already names the example.
- R2 sugg. 7: solutions only; listed below.
- R3 suggs.: 8.7(c)(iii) ($\lambda_I=\rho_I$), 8.9 smash remark, 10.8(e) "every object initial", 11.8(d) "Recall", 11.8 stars. These are minor, with no reader gain worth the extra text.
- R4 suggs. 4, 6, 7: 12.15(b) remark, "over $\mathbf{Set}$", atlas entry 12.13. Minor.
- R5 suggs.: 12.17(a) solution line and the 12.23(d) solution note are solutions-only (listed below). The 12.23(d) "pointed" remark is minor.
- R6 sugg. 1: new 12.26(e) on localization by flat functions. The reference needs verifying, and the reviewer flagged it.
- R6 sugg. 2: new partitions-of-unity part on the Warner axioms. Out of scope for a fixes edition.
- R6 sugg. 4: switch to the Bott–Tu convention. R6-01 was fixed with the existing convention, and a note was added.
- R6 sugg. 5: period-map remark in 12.31(c). That part already grew (R6-07).

---

## Solutions affected

For the solutions agent: `Category-Theory-Through-Problems-Hints-and-Solutions` should go to v3 (or v4). Add under the concordance: "v3: no renumbering; new problems 2.9, 8.9, 11.8; new parts 4.2(e), 5.1(d), 10.8(e), 12.23(d). v4: no renumbering; new part (e) of the prerequisite 'sheaf property on basic opens'; 11.6 relabeled Core; star changes: metric prerequisite ★★, vector bundles ★★★, differential forms ★★★; partitions of unity tagged Challenge (give an *Outline*)." The v3 pending entries in `Category-Theory-Through-Problems-v3-Changes.md` are still owed; where v4 changed those statements, follow the v4 text (marked **[v3 pending, v4 text]** below).

### Entries that are wrong or must change because the statement changed

- **1.15** (R1-09): the Comparison must cover 1.13 and 1.14. Add: "In commutative rings ($\mathbb Z\to\mathbb Q$) the missing ingredient is an inverse arrow; test maps are plentiful, but every one is determined on $\mathbb Z$."
- **2.8** (R1-10): state the convention ($\beta\alpha$ = $\alpha$ first). Write $\bar\alpha\alpha\simeq c_{\alpha(0)}$, not $\alpha\bar\alpha$. Add the unit laws: $\gamma c\simeq\gamma$ by a $\phi$ constant on half the interval.
- **3.2** (R1-15): (d) $\operatorname{el}F=(1\downarrow F)$ and $\operatorname{el}P=(1\downarrow P)^{op}$; "representing pair = terminal in $\operatorname{el}P$" matches "initial in $(1\downarrow P)$".
- **Polynomial prerequisite** (R1-17), optional: in (c), irreducibles in $K[x]$ are prime by Bézout; in (e), $\det$ is irreducible, hence prime.
- **4.9 Comparison** (R1-22): answer the rephrased question. (b) carries over verbatim because the axioms are equations; (a) must be redone for each structure.
- **Field prerequisite (b)** (R2-10): add a line: $R/\mathfrak m$ is a field iff $\mathfrak m$ is maximal (correspondence of ideals); in a PID, $(m)$ is maximal iff $m$ is irreducible.
- **Galois prerequisite (d)** (R2-01): use the product of the *distinct* orbit polynomials; distinct orbits are disjoint, so the product has distinct roots. (e) relies on this.
- **5.8** (R2 sugg. 1): (c) now also asks, for normal $H$, that $G\to\operatorname{Aut}(E/K)$ is onto (extend $\sigma\in\operatorname{Aut}(E/K)$ to $L$ by the Galois prerequisite (c), since $L$ splits the same polynomial over $E$), with kernel $H=\operatorname{Gal}(E)$, so $\lvert\operatorname{Aut}(E/K)\rvert=[G:H]=[E:K]$ and $E/K$ is Galois. Also (R2 sugg. 7): in the Comparison write "(cited for general algebraically closed $k$; proved for $\mathbb C$)".
- **Metric prerequisite** (R2-08, R2-15): now ★★, with a stated topology. Optionally add: metric spaces are Hausdorff (balls of radius $d(x,y)/2$).
- **6.3(e)** (R2-11): add that by 5.3(c) (natural in $M$) and right exactness, it suffices to preserve injections.
- **7.6** (R2-13, R2 sugg. 5): (c) $x+_1y=a(\delta_x)=x$ and $x+_\lambda x=a(\delta_x)=x$ by the unit law. By $a\circ Da=a\circ\mu$, $(x+_\lambda y)+_\mu z=a(\lambda\mu\delta_x+\mu(1-\lambda)\delta_y+(1-\mu)\delta_z)=x+_{\lambda\mu}(y+_\nu z)$ with $\nu=\mu(1-\lambda)/(1-\lambda\mu)$. (d) Algebra maps are the maps preserving arbitrary joins.
- **8.1(e)** (R3-02, R3-03): replace "rank = number of steps to right-normal form" (ill-defined) with $r(u\otimes v)=r(u)+r(v)+\lvert u\rvert-1$ ($\alpha_{X,Y,Z}$ lowers it by $\lvert X\rvert$). Add the last step: any composite of associators and inverses between two bracketings equals (forward path to normal form) followed by the inverse of the other forward path.
- **8.4(d)** (R3-04): the unit $\mathrm{coev}\otimes1$ and counit $\mathrm{ev}\otimes1$ give $V^*\otimes-\dashv V\otimes-$ (the zigzags are the triangles); then $V\otimes-\dashv V^*\otimes-$ via $\sigma$.
- **8.7(b)** (R3 sugg.): the units may now differ a priori; the existing unit computation in the solution becomes a required step.
- **8.8(d)**: consistent with the new definition of local compactness ("every neighborhood contains a compact neighborhood"). Replace "(local compactness plus Hausdorff)" with "(local compactness)".
- **Enough-injectives prerequisite (a)** (R3-09): now says "left ideal". The solution's $I=\{r:rb\in A'\}$ is already a left ideal; say so.
- **10.8(b)** (R3-10): add the freeness line (each $G$-orbit of tuples contains exactly one tuple with first entry $1$).
- **11.6** (R3-14, R3-15): now **Core**, and (c) changed: $y$ is dense because $\widehat A(y-,P)\cong P$ (Yoneda); from (b), $\operatorname{Lan}_yy\cong1$.
- **12.2** (R4-18): (d) is reworded (one-dimensional $K^H$ via reciprocity).
- **12.6** (R4-03, R4-05): $\gamma_x$ constant. Uniqueness: $\pi_1(X,x)$ is generated by the images of $\pi_1(U,x)$ and $\pi_1(V,x)$ (subdivide a loop and insert the chosen $\gamma$'s). (c) $U\cap V$ is path connected.
- **12D sheaf-property prerequisite** (R4-01, R4-06): (d) now has new content: primes of $A_g$ ↔ primes avoiding $g$; $D(f)\subseteq D(g)\Rightarrow g/1\in A_f^\times$ (a maximal ideal of $A_f$ containing $g/1$ contracts to a prime in $D(f)\setminus D(g)$); restrictions are well defined. New **(e)**: arbitrary covers (finite subcover by (b) for $A_g$; agreement with the remaining $D(f_k)$ by injectivity for the cover of $D(f_k)$ by the $D(f_kf_i)$).
- **12.9(c)** (R4-07): $A_{\mathfrak p}$ is local: $a/s\notin\mathfrak pA_{\mathfrak p}$ means $a\notin\mathfrak p$, so $s/a$ is an inverse.
- **12.10(c)** (R4-23, R4 sugg. 1): give both routes (affine cover plus gluing; or $\operatorname{Hom}(T,\operatorname{Spec}R)\cong\operatorname{Hom}(R,\mathcal O_T(T))$ with (b)).
- **12.12(a)** (R4-17): can now cite prerequisite (c).
- **12.15** (R4-02, R4-25): Proof (b) adds: $\widehat A\ni\mu_X(\mathcal W)$ iff $\widehat A\in\mathcal W$, so $\mathcal W$ converges to $\mu_X(\mathcal W)$, and $\mu_X$ is the limit map. The Comparison should say "(a) adapts to every space using $C(X,[0,1])$; the unit is an embedding exactly for Tychonoff spaces".
- **Compactness prerequisite (d)** (R4-13): use the positive lower bound from compactness of $f(X)$, not a minimum.
- **12.17** (R5-09, R5 sugg.): notation $\mathbb Z[\pi_0(X)]$. Add a line for (a): the kernel consists of combinations with coefficient sum zero on each component, which are sums of differences $y-x=d(\text{path})$.
- **12.18** (R5-02, R5-12, R5 sugg.): (b) is now for finite $X,Y$. (d) needs the Boolean-algebra ultrafilter lemma (Zorn on proper filters of $B$; maximality gives $b$ or $\neg b$), and the observation $S(\mathcal P(Y))=\beta Y$.
- **12.20** (R5-06, R5-07): (c) now asks for a proof. If $\varphi(a)=\psi$ and $f(a)=a^2$ on $C_5$, compatibility forces $\psi=\psi^4$, impossible for $\psi$ of order $5$. Comparison: only the natural map and its injectivity survive; the counting step does not, and for infinite groups surjectivity is a theorem of harmonic analysis.
- **12.22** (R5-01): the action is now **left**. Write $[\gamma]\cdot e$ as $[\gamma]e$ (endpoint of the lift of $\gamma$ from $e$), with $(gh)e=g(he)$ because $gh$ means "first $h$".
- **Universal-cover prerequisite (d)** (R5-01): now the right action $[\gamma]\cdot g=[\gamma g]$ (first $g$, then $\gamma$). Free; transitive on fibers via $[\gamma']=[\gamma]\cdot[\gamma^{-1}\gamma']$. It commutes with the left fiber action $\delta[\gamma]=[\delta\gamma]$.
- **12.24** (R5-01): (a) fiber $=G$ with the left regular action, $\delta\cdot[g]=[\delta g]$. (b) $\widetilde X\times_GS$ for left $S$, with $(\tilde xg,s)\sim(\tilde x,gs)$; the fiber over $x$ is $\{[[c_x],s]\}\cong S$ and $\delta$ acts by $s\mapsto\delta s$. (c) Left $G$-sets. (d) $\widetilde X$ (right $G$-space over $X$) plays the role of $k[G]$ (right $k[H]$-module).
- **12.25(a)**: note that $n\mapsto(xH\mapsto xnH)$ is an anti-isomorphism $N(H)/H\to\operatorname{Aut}_G(G/H)$; compose with inversion.
- **Covering-maps prerequisite (a)**: $n\ne0$.
- **IFT prerequisite (d)** (R6-02): the corollary now assumes $DF$ injective at every point of $U$. Say where this is used: $g$ lands near points where (d) applies.
- **Partitions of unity** (R6-10, R6-11, R6-26): now Challenge, so give an *Outline*. (a) concentric balls, and extension by $0$ (compact implies closed in a Hausdorff space). (b) basis with compact closures; $K_0=K_{-1}=\varnothing$.
- **Vector bundles** (R6-15, R6-16, R6-27): now ★★★. (a) Smoothness of the $g_{ij}$; for the glued space, Hausdorff (separate points in one chart, or in disjoint base opens) and second countable (countable cover). (d) Replace "the remaining coordinates give a frame of the kernel" (false as written) by: if $\phi(s_j)=\sum_{i\le k}a_{ji}\phi(s_i)$ for $j>k$, then the $s_j-\sum_ia_{ji}s_i$ ($j>k$) form a frame of $\ker\phi$.
- **Differential forms** (R6-08, R6-09, R6-21, R6-27): now ★★★. (c) pullback properties; $d\varphi^*=\varphi^*d$ by computing both sides on $f\,dx_I$ with $\varphi^*dx_i=d\varphi_i$ and $d(d\varphi_I)=0$; forms on manifolds by compatible families. (d) the sign under $t\mapsto1-t$.
- **Poincaré prerequisite (b)** (R6-01): the identity is $1-\pi^*s^*=dK+Kd$. Type I: $K\omega=0$ and $Kd\omega=(f-f(x,0))\pi^*\alpha$. Type II: $dK\omega=\omega+\sum_j\partial_jF\,dx_j\wedge\pi^*\alpha+F\pi^*d\alpha$ and $Kd\omega=-\sum_j\partial_jF\,dx_j\wedge\pi^*\alpha-F\pi^*d\alpha$, with $F=\int_0^tf$; also $s^*\omega=0$. The current solution's "both sides equal $f\,dt\wedge\pi^*\alpha$" is false and must go.
- **12.26(c)** (R6-05): an $\mathbb R$-algebra map $C^\infty_{N,q}\to\mathbb R$ has a maximal ideal as kernel, which is $\mathfrak m_q$, so it is $g\mapsto g(q)$. Hence $(f^\#g)(p)=g(f(p))$, $f^\#=f^*$, and $f$ is smooth by the first part.
- **12.28 Comparison** (R6-22): add that the chain rule is also hidden in "smooth maps compose" (needed for $f^*$ and $\mathbf{Man}$).
- **12.30** (R6-03, R6-04, R6-17, R6-18, R6-23): (c) uses the stated sign convention. (d) base case $S^0$; $U\cap V\cong\mathbb R^n\setminus\{0\}\simeq S^{n-1}$ via the smooth homotopy with $g$. (e) rewrite along the book's new steps (i)–(iii): the contracting homotopy for fine sheaves on a fixed cover; the splitting sequences $\mathcal Z^q\to\Omega^q\to\mathcal Z^{q+1}$, exact on Čech cochains of a good cover; $\check H^1(\mathcal U,\mathcal Z^q)\cong H^{q+1}_{dR}(M)$ and $\check H^p(\mathcal Z^q)\cong\check H^{p-1}(\mathcal Z^{q+1})$ for $p\ge2$; induction. The double complex may stay as a marked alternative. **Remove the anchor link** `[injectives prerequisite](#prep-injective)` and refer to it in words.
- **12.31** (R6-07): (c) the period map: local primitives along a Lebesgue subdivision; invariance under endpoint-fixed homotopy on a grid; agreement with the smooth integral.

### Entries missing (coverage gaps)

- **Cosets prerequisite** (Chapter 1) (R1-23): $gH=g'H\iff g^{-1}g'\in H$; overlapping cosets coincide; $g=r\cdot(r^{-1}g)$.
- **4.2(a)–(c)** (R1-23, R1 sugg. 7): the initial topology is generated by the $f_i^{-1}U$; maps into it are continuous iff their composites are; dually for final topologies; the special cases.
- **4.4(b)** (R1 sugg. 5), optional expansion: paste the identity-sided square over $m'$ to the left of the given pullback; the outer square is a pullback because $m$ is monic; apply (a).
- **10.7(c)** (R3-18): the class is the image of $1$ under $\operatorname{Hom}(P_1,k)$, a generator of $\operatorname{Ext}^1$.
- **11.2(c)** (R3-18): add the dual: $(a,1_{Ja})$ is initial in $(Ja\downarrow J)$ for $\operatorname{Ran}$.
- **11.6, 11.7** (★★★) (R3-18): condensed solutions (currently hints only).
- **12.2(c),(d)** (R4-21): $\operatorname{Hom}_G(\mathbb C\oplus K,K)=0\oplus\mathbb C$; by reciprocity this equals $K^H$, spanned by $(1,1,-2)$.
- **12.8(b)** (R4-22): lift germs, shrink, use (a) on overlaps, glue; injectivity by (a); componentwise inverses are natural (2.5(b)).
- **12.14(a),(b),(d)** (R4-24): including why $\beta a(\mathcal W)=\mathcal U$ ($a\circ s$ is the inclusion $c(A)\hookrightarrow X$).
- **Van Kampen with several base points prerequisite** (★★★) (R5-04): new entry. (a) functoriality of $\gamma_z^{-1}\alpha\gamma_y$; why each $\gamma_y$ lies in the right open set. (b) compose with the retractions, extend by 12.5, restrict; uniqueness by applying $r_X$ to a factorization into $U$- and $V$-pieces. (c) single point.

### v3 pending entries (from the v3 changes file), with the v4 statement changes

- **2.9** **[v3 pending, v4 text]**: as listed in v3. Also: transitivity uses the pasting lemma (Background before 2.8); the quotient by a congruence; (c) now includes "$D^n$ is isomorphic to a point" (straight-line homotopy); (e) uses 2.5(c).
- **4.2(e)** **[v3 pending, v4 text]**: use the given map $x\mapsto(\sin(\pi\lvert x\rvert)x/\lvert x\rvert,-\cos(\pi\lvert x\rvert))$; $D^n$ is compact as a closed subset of $[-1,1]^n$ (tube lemma); quotients of compact spaces are compact; Urysohn (c). New: the wedge as a pushout, and the torus homeomorphism (continuous bijection from the pushout $S^1\vee S^1\cup_{b^{-1}a^{-1}ba}D^2$, or equivalently the square with sides identified, onto $S^1\times S^1$).
- **5.1(d)** **[v3 pending, v4 text]**: follow the guided argument now in the statement (constant on the closure by 1.13(c); last time $t_0$ on the segment, and the oscillation of $\sin(1/x)$). Discussion: $\{0,1\}^{\mathbb N}$ is not discrete, so the discrete functor does not preserve products and has no left adjoint on $\mathbf{Top}$.
- **8.9** **[v3 pending, v4 text]**: (c) follows the new guidance (composites of quotient maps; continuity after uncurrying). (d) is **rewritten** (R3-01): (a) already gives $\Sigma\dashv\Omega$ on all pointed spaces; compactly generated spaces are needed for arbitrary exponents $A$ (e.g. $\mathbb Q$, 8.8(c)) and for the homeomorphism $\operatorname{Map}_*(\Sigma X,Y)\cong\operatorname{Map}_*(X,\Omega Y)$.
- **10.8(e)** **[v3 pending, v4 text]**: the quotient map is $(g_0,\ldots,g_n)\mapsto(g_1^{-1}g_0,\ldots,g_n^{-1}g_{n-1})$; the bar coordinates $g_{i-1}^{-1}g_i$ give $BG^{op}\cong BG$.
- **11.8** **[v3 pending, v4 text]**: (b) a cocone is compatible with every monotone $\theta$, which is exactly naturality.
- **12.23(d)** **[v3 pending, v4 text]**: $r(x)=x+t(x)(x-f(x))$ with $t(x)\ge0$ the larger root; leading coefficient $\lvert x-f(x)\rvert^2>0$, so the root is continuous; on $S^1$, $x\cdot(x-f(x))=1-x\cdot f(x)\ge0$ gives $t=0$. Contradiction: $\pi_1(r)\pi_1(i)=1_{\mathbb Z}$ factors through $\pi_1(D^2)=0$.

### No change needed (statement clarified only; current solution already matches)

3.7 (R1-16), Artin (d) (R2-05), 5.6(c) (R2-06), 5.7(b) (R2-07), 6.4 (R2-09 definitions), 7.2(b) (R2-12), 9.2(c) (R3-17), 12.5 (R4-14), 12.21(c) (R5-08), Urysohn (b) (R4-16), Nullstellensatz (b) (FTA now cited; optionally say so), manifold prerequisite (R6-12, R6-19), IFT (b),(c) (R6-13, R6-14).

---

## Style-guide housekeeping (for whoever maintains `shared/Category-Theory-Through-Problems-Style-Guide-v3.md`)

- §1: "15 Two proofs problems" should be 17; the sentence "the snake lemma 6.6" should read as in the v4 introduction (R1-05, R1-06, R2-02). Edition line: v4.
- §3: "four running examples" should be five (R1 sugg. 4).
- §12 (contents): 11.6 is now [Core: density]; the metric prerequisite is ★★; vector bundles and differential forms are ★★★; partitions of unity is (Challenge ★★★); the Contents entry for Chapter 1 has been corrected in the book.
- §4: the anchor list could mention `prep-` anchors on Background paragraphs (as already used for `prep-groups`, `prep-characteristic`; new: `prep-pasting`).
