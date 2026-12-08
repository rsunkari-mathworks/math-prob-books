# *Topology Through Problems, Volume I: General Topology*: exports table (v1)

*The interface between Volume I and the analysis series (and Volume II). It follows section 5 of* `Topology-Book-Requirements-from-Analysis-Series-v1.md` *and section 8 of the Volume I outline (v2). The requirements file names the deliverable* `Topology-Exports-v1.md`*; with the split into two volumes, Volume I's exports are published here as* `Topology-I-Exports-v1.md`*, and Volume II publishes its own (E16–E22).*

**Publication stage.** First version, published by Session I-3 (editor of Parts I–II), 2026-12-08. It contains:

1. the complete *Nets and Filters* → Volume I numbering map, problem by problem, from Part 0 to the Epilogue (section 1);
2. exports **E11, E12 and E13**, whose problems lie in Parts I–II (section 2).

Session I-10 (editor of Part III) extends this file with E1–E10, E14 and E15 (section 3 lists their provisional locations). Both stages keep the map.

**Stability.** The problem numbers in this file are **stable from this publication on**. If any number moves later, a concordance row (previous → current, with the reason) is added to section 4 of this file and to section 10 of the ledger; no number is reused for different content.

**How to cite.** Analysis books cite as "Topology I, Problem 9.3 (E11)". A lettered part is cited with its letter, for example "Topology I, Problem 6.7(a) (E12)". Old *Nets and Filters* citations convert by section 1: Analysis Book I's citations *Nets and Filters* 1.7 and 7.5 become **Topology I, Problems 4.7 and 10.5**.

---

## 1. *Nets and Filters* (v2) → Volume I numbering map

**General rule.** *Nets and Filters* Part $p$ ($p=1,\dots,7$) is Chapter $p+3$ of Volume I, with the problems in the same order; NF Part 0 is distributed over the opening toolkit and Chapters 1–3; the NF Epilogue E.1–E.3 is 10.6–10.8 (Section 10B). NF Part 6 is Chapter 9 (Sections 9A = 6.1–6.5 and 9B = 6.6–6.11); NF Part 7 is Section 10A of Chapter 10.

**Changes that apply to every problem** (not repeated in the table): house format (problem headers, lettered parts as bullets, anchors `problem-C-N`, stars); a problem marked ★ in NF (meaning harder) has the star rating of the outline's table (★★★ for every NF-★ problem), and an NF part marked ★ carries the tag *(Harder.)*; uses of choice are tagged *(Choice: …)*; terms that Part I already defines are recalled, not redefined. NF's Introduction is the section "Why nets and filters" at the start of Chapter 4. Each NF Checkpoint is kept, and is followed by a new one-line Exit (Exits 4–10). No NF problem was moved, merged, split into two problems or dropped.

| NF number | New number | Notes (any deviation) |
|---|---|---|
| 0.1 | 2.2 | NF 0.1(a)–(c) → 2.2(a)–(c); 2.2 adds (d) (box topology) and (e) (Hausdorff products, closure of products). When NF cites 0.1(c) for initial topologies in general (NF 3.7(d), three-proofs table), the reference is now 2.1(b). |
| 0.2 | 3.4 | NF 0.2(a), (b), (c) → **3.4(a)** (merged into one part, with a choice-free separation lemma added). NF 0.2(d) → **3.4(b)**. (The outline's example "0.2(d) → 3.4(d)" is wrong: 3.4(d) is the extreme value theorem.) 3.4(c) and 3.4(d) are new. References to 0.2 in NF 4.9 → 3.4. |
| 0.3 | T2 | Toolkit problem. |
| 0.4 | T1 | Toolkit problem. |
| 0.5 | T3 | New part (d) defines $[0,\omega_1]$ and proves its basic properties. The NF Part 0 Checkpoint now follows T3. |
| 0.6 | 1.5 | NF 0.6(a) → 1.5(a), NF 0.6(b) → 1.5(b). Generalized from well-orders to arbitrary total orders (subbasis of open rays), with the least-element description kept as a special case; parts (c) ($\mathbb R$) and (d) (initial segments) are new. "0.5, 0.6" → "T3, 1.5". |
| 1.1 | 4.1 | — |
| 1.2 | 4.2 | Lettered parts (a)–(c) added; NF statement kept as the lead. |
| 1.3 | 4.3 | Lettered parts (a)–(b) added; (b) prescribes the route through 4.2 and 1.3(a)(iv). |
| 1.4 | 4.4 | — |
| 1.5 | 4.5 | Lead recalls "countable neighborhood base" and "continuous at $p$" from Part I instead of defining them. NF's part asking to prove that metric spaces have countable neighborhood bases is now **4.5(d), a recall** of 3.7(a) compared with Exit 3(b). |
| 1.6 | 4.6 | — |
| 1.7 | **4.7** | NF part-level ★ → *(Harder.)* on 4.7(c). **Cited by Analysis Book I as NF 1.7.** |
| 2.1 | 5.1 | — |
| 2.2 | 5.2 | — |
| 2.3 | 5.3 | Split into (a)–(b). |
| 2.4 | 5.4 | — |
| 2.5 | 5.5 | — |
| 3.1 | 6.1 | — |
| 3.2 | 6.2 | — |
| 3.3 | 6.3 | 6.3(b): "$X=[-\infty,+\infty]$" now says "with its order topology (1.5)". |
| 3.4 | 6.4 | Lettered parts (a)–(b) added, with guided steps. |
| 3.5 | 6.5 | 6.5(c) recalls from 1.6(c) that the cofinite topology is T1 and not Hausdorff, and keeps the sequence fact. |
| 3.6 | 6.6 | Split into (a)–(d); (d) recalls the box topology from Chapter 2. |
| 3.7 | 6.7 | **6.7(a) also states the net version** (export E12 needs "nets and filters converge iff their images do"). 6.7(c) recalls 2.1(d); 6.7(d) cites 2.1(b) as the traditional proof (NF cited 0.1(c)). Label "Three proofs and Core". |
| 4.1 | 7.1 | — |
| 4.2 | 7.2 | — |
| 4.3 | 7.3 | A Bridge (a subnet built from a refinement) now precedes it. |
| 4.4 | 7.4 | Lettered parts (a)–(c) added with guided routes; the roman items (i)–(iv) are kept, so "4.4(iii)" → "7.4(iii)". |
| 4.5 | 7.5 | 7.5(c): "Recall the tube lemma (3.5(a)) and use it to show that $X\setminus\pi_X(C)$ is open." |
| 4.6 | 7.6 | — |
| 4.7 | 7.7 | The traditional proof is 3.4(a), recalled in the lead. |
| 4.8 | 7.8 | Lead recalls "sequentially compact" from Chapter 3. |
| 4.9 | 7.9 | Traditional proofs recalled from 3.4(a) and 3.4(c) (lead, (c), (d)). |
| 4.10 | 7.10 | 7.10(a): "Traditional proof: reread 3.5(c)." Comparison kept. |
| 5.1 | 8.1 | — |
| 5.2 | 8.2 | — |
| 5.3 | 8.3 | — |
| 5.4 | 8.4 | — |
| 5.5 | 8.5 | Split into (a)–(b). |
| 5.6 | 8.6 | A Bridge (why universal subnets cannot be subsequences) now precedes it. |
| 5.7 | 8.7 | — |
| 5.8 | 8.8 | Lead points to 8.3(b) for a nonprincipal ultrafilter. NF part-level ★ → *(Harder.)* on 8.8(e). |
| 6.1 | 9.1 | 9.1(a)–(b) recall 3.5(b) (the tube-lemma proof is given in Part I); the content of 9.1 is the comparison (c). |
| 6.2 | 9.2 | Lead recalls "subbasis" from 1.1(b); the name "subbase" is kept. |
| 6.3 | **9.3** | Split into (a)–(c). Statement in bold, tagged as export E11. |
| 6.4 | 9.4 | — |
| 6.5 | 9.5 | — |
| 6.6 | 9.6 | The 9B Definitions recall bases, dense sets and embeddings from Part I instead of redefining them, and add "dense embedding". |
| 6.7 | 9.7 | Split into (a)–(b). |
| 6.8 | 9.8 | — |
| 6.9 | 9.9 | "0.2(d)" → 3.4(b) in 9.9(b). |
| 6.10 | 9.10 | — |
| 6.11 | 9.11 | NF part-level ★ → *(Harder.)* on 9.11(b). |
| 7.1 | 10.1 | Section 10A heading (new) precedes it; the Definitions recall "diameter" from Chapter 3. |
| 7.2 | 10.2 | Lettered parts (a)–(c) added with guided routes. |
| 7.3 | 10.3 | — |
| 7.4 | 10.4 | — |
| 7.5 | **10.5** | A Background paragraph before it defines null sets and almost-everywhere convergence elementarily. **10.5(c) reworded** (editor I-3, erratum): "no topology on the set of measurable functions in which a sequence converges to $f$ exactly when it converges to $f$ almost everywhere"; the NF wording did not fix the limits, which the guided proof needs. **Cited by Analysis Book I as NF 7.5.** |
| E.1 | 10.6 | Split into (a)–(b). |
| E.2 | 10.7 | Items 1–5 → 10.7(a) items 1–5; the questions → 10.7(b). |
| E.3 | 10.8 | Split into (a)–(c). |

**Unnumbered NF material.** Introduction → "Why nets and filters" (anchor `why-nets-and-filters`), with its five senses, three-proofs table (renumbered, Part I as the traditional column), roadmap, dictionary, suggested routes and choice list. Each Part's Checkpoint → the Checkpoint at the end of the corresponding chapter. Epilogue heading → Section 10B "What each language is for".

## 2. Exports E11–E13

| Export | Exact statement as proved | Problem number | Hypotheses actually used | Consumed by |
|---|---|---|---|---|
| **E11** Tychonoff's theorem | **Let $(X_i)_{i\in I}$ be any family of compact spaces. Then $\prod_{i\in I}X_i$, with the product topology, is compact.** "Compact" does not include Hausdorff. The cases $I=\varnothing$ (a one-point space) and "some $X_i=\varnothing$" (the empty space) are included, 9.3(b). The full set of proofs: 9.1 (finite products, by the tube lemma, recalling 3.5(b)); 9.2 (Alexander's subbase lemma); 9.3 (ultrafilters); 9.4 (universal nets). | **9.3** (with 9.1–9.4) | Each factor compact; no Hausdorff or other separation hypothesis. The proof in 9.3 uses: compactness ⇔ every ultrafilter converges (8.5, through the ultrafilter lemma 8.3, i.e. Zorn's lemma); product convergence of filters (6.6); and a choice function picking one limit in each factor, which is not needed when the factors are Hausdorff (9.3(c)). Tychonoff's theorem implies the axiom of choice (9.5), so some choice is unavoidable. | Analysis I.2, III.16; within Volume I: 12.4, 14.5, 15.2 (planned) |
| **E12** Initial topologies | (i) *Construction* (2.1(a)): for maps $f_i:X\to Y_i$ ($i\in I$) from a set into spaces, there is a coarsest topology on $X$ making every $f_i$ continuous, with subbasis the sets $f_i^{-1}(V)$, $V$ open in $Y_i$ (or $V$ in a subbasis of $Y_i$). (ii) *Universal property* (2.1(b)): **give $X$ the initial topology; a map $g:Z\to X$ from any space $Z$ is continuous exactly when every composite $f_i\circ g$ is continuous**; this property characterizes the initial topology. (iii) *Special cases* (2.1(d)): **the subspace topology on $A\subseteq X$ is the initial topology for the inclusion, and the product topology on $\prod_iX_i$ is the initial topology for the projections**; hence a map into a subspace (or a product) is continuous exactly when its composite with the inclusion (or each coordinate) is, and an injective $f:X\to Y$ is an embedding exactly when $X$ carries the initial topology for $f$. (iv) *Nets and filters* (6.7(a)): **a filter $\mathcal F$ on $X$ converges to $p$ in the initial topology exactly when $(f_i)_*\mathcal F\to f_i(p)$ for every $i$; a net $(x_d)$ converges to $p$ in the initial topology exactly when $(f_i(x_d))$ converges to $f_i(p)$ for every $i$.** Also proved: transitivity of initial topologies (2.1(c)) and the sequence version of (iv) (2.1(e)). | **2.1(b)**, **2.1(d)**, **6.7(a)** (supporting: 2.1(a), (c), (e)) | None beyond the data: $X$ any set, $I$ any index set (possibly infinite or empty), $Y_i$ arbitrary spaces; no separation or countability hypotheses. No use of choice. The proof of (iv) uses only the subbasis of (i) and closure of filters under finite intersections; the net form follows through tail filters (5.1, 6.1(b), 6.2(a)). | Analysis III.16 (weak and weak-* topologies) |
| **E13** Connectedness in $\mathbb R^n$ | (i) (3.3(a)) **An open connected subset $\Omega$ of $\mathbb R^n$, or more generally of a normed space, is polygonally path-connected**: any two points of $\Omega$ are joined by a finite concatenation of segments $t\mapsto(1-t)p+tq$ lying in $\Omega$. In $\mathbb R^n$ the segments can be taken parallel to the coordinate axes (3.3(b)). (ii) (3.2(c)) **In a locally path-connected space, the path components are open, and they are exactly the components**; in particular the components are open. Also proved in 3.2(c): open subsets of normed spaces are locally path-connected, and an open subset of $\mathbb R^n$ has at most countably many components, each open. | **3.3(a)**, **3.2(c)** | (i) $\Omega$ open and connected in a real normed space; only the convexity of balls is used (no completeness, no finite dimension); no choice. 3.3(c) shows that neither "open" nor "connected" can be dropped. (ii) Local path-connectedness only, in the sense "every neighborhood of $x$ contains a path-connected open neighborhood of $x$"; concatenation of paths uses the pasting lemma (1.3(c)); no choice. | Analysis II.7 |

## 3. Exports still to be published (Session I-10)

Provisional locations from the outline (section 8); not yet confirmed, and **not to be cited** until Session I-10 publishes them here.

| Export | Provisional location | Consumed by |
|---|---|---|
| E1 Normality (metric; compact Hausdorff) | 11.2(a), (b) | III.16; used by E2–E4 |
| E2 Urysohn's lemma | 11.4 | used by E3, E4 |
| E3 Urysohn, LCH form, with the $K\subseteq V\subseteq\overline V\subseteq U$ lemma | 13.1(c), 13.3 | I.5, III.16 |
| E4 Tietze, bounded and unbounded | 11.6 | I.2, I.5 |
| E5 Partitions of unity on compact sets, LCH | 13.4 | III.16 |
| E6 Urysohn metrization; compact Hausdorff metrizable iff second countable | 12.2, 12.3(a) | III.16 |
| E7 One-point compactification; open subsets of LCH spaces | 13.2(a), 13.1(b) | III.16 |
| E8 Exhaustion by compacts, explicit for open $\Omega\subseteq\mathbb R^d$ and $\Omega\subseteq\mathbb C$ | 13.5(b), (c) | I.2 (Problem 2.5), I.5, II.9 |
| E9 Compact convergence metrizable; equals compact-open | 14.1, 14.2 | II.9 |
| E10 General Ascoli (Munkres 47.1), with Lemmas A and B | 14.4, 14.5 | I.2, II.9 |
| E14 Stone–Čech for Tychonoff spaces; $C(\beta\mathbb N)\cong\ell^\infty$ | 15.2, 15.4 | III.14 |
| E15 Uniform spaces | 16.1–16.5 (lemma: 16.2) | optional |

## 4. Concordance

| Previous | Current | Reason |
|---|---|---|
| — | — | No number has moved since publication. |
