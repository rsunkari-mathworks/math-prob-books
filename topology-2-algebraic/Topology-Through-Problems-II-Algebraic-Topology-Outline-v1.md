# *Topology Through Problems, Volume II: Algebraic Topology*: outline and drafting brief (v1)

*For the agents drafting Volume II. This file fixes the scope, structure, every chapter and problem, the results imported from Volume I, the exports promised to the analysis series, and the drafting procedure. Format, labels, stars, anchors, workbook and build pipeline follow the* Category Theory Through Problems *Style Guide (v3), sections 3–10. The standing instructions for agents are in section 9 of the Volume I outline (`Topology-Through-Problems-I-General-Topology-Outline-v2.md`) and apply here with "II" in place of "I" in all file names. Agent prompts and attachment lists are in* `Topology-Through-Problems-Agent-Prompts-v1.md`.

---

## 1. What the book is

**Title:** *Topology Through Problems, Volume II: Algebraic Topology*. **Subtitle:** *A problem book from the fundamental group to Steenrod squares*. **Edition:** first edition (v1).

**Scope.** The core of Hatcher, *Algebraic Topology*, Chapters 0–4, with selected additional topics (1.A, 1.B, 2.B, 2.C, 3.B). It adds the homotopy theory of Bredon, *Topology and Geometry*, Chapter VII, including Steenrod squares, and the applications in Munkres, *Topology*, Chapters 10 and 14. **Out of scope:**
- differential topology (smooth manifolds, transversality, Sard, de Rham), which belongs to the geometry book;
- spectral sequences, K-theory and characteristic classes, beyond pointers in the exit problems.

**Thesis.** Algebraic invariants are functors. Each one turns a topological question into an algebraic one, and each one is blind to something. Every chapter asks three questions: what the new invariant sees, what it cannot see, and which earlier problem it settles. **Applications appear as soon as the theory allows them**, as in Munkres, not in an appendix. For example:
- Brouwer's theorem in dimension two right after $\pi_1(S^1)$;
- the Jordan curve theorem right after excision;
- Borsuk–Ulam right after the cohomology ring of $\mathbb{RP}^n$.

**Signature device: Two proofs.** Many classical theorems have two genuinely different proofs: lifting against van Kampen, homotopy against homology, combinatorics against functoriality, cochains against cohomology rings. Each Two proofs problem uses parts (a), (b) and (c) Compare, as in the series.

**Reader and background.** The reader has Volume I, or equivalent point-set topology: quotients, compactness, Lebesgue numbers, LCH spaces and the compact-open topology. Group theory, linear algebra and abelian groups are assumed at an undergraduate level. Anything more (free groups, presentations, Tor and Ext over $\mathbb Z$) is built as problems. Category theory is not required. The relevant problems of the category theory book are cross-referenced for readers who know it.

**Size target.** 20 chapters, about 130–145 numbered problems (128 planned) plus 4–6 prerequisite problems, about 2,600–3,000 lines of markdown.

## 2. Conventions

These are Volume I's conventions (compactness without Hausdorff, neighborhoods, $\mathbb N=\{1,2,\dots\}$, the closed-ball convention, choice flagged), plus:

- **Paths:** $\alpha\cdot\beta$ means *$\alpha$ first, then $\beta$*. In the fundamental groupoid, composition is written right to left as in the category theory book, so $[\beta]\circ[\alpha]=[\alpha\cdot\beta]$. State this in "How to use this book" and again in Chapter 2.
- **Pointed spaces:** pointed maps and pointed homotopies; $[X,Y]$ and $[X,Y]_*$ for free and pointed homotopy classes. CW complexes are pointed at a 0-cell.
- **Coefficients:** homology and cohomology have integer coefficients unless another group is written.
- **CW complexes** carry the weak topology. "Finite" means finitely many cells.
- **Simplices:** $\Delta^n$ has its vertices ordered; face $i$ omits vertex $i$, with vertices numbered from $0$.
- **Signs** follow Hatcher where conventions differ. Note this once in the introduction.

## 3. Labels, numbering, anchors

As in the style guide, sections 4 and 10, and the Volume I outline, section 3. There are no capstone sections: applications are ordinary problems, usually labeled **Application**. Lettered sections, where used, get anchors `section-Na`.

## 4. Structure

**Front matter:**
- **Introduction:** scope; thesis; Two proofs with a miniature example (Brouwer in dimension two by $\pi_1$ and by a combinatorial argument); labels; roadmap; running examples; **Imported results from Volume I** (a table with exact statements and Volume I numbers); mapping to the category theory book.
- **How to use this book.**
- **Reading routes:** for example, "for analysis" (Chapters 2–3 only), "for geometry" (Chapters 2–5, 7, 9, 12–14), and the full course.
- **Contents.**

**Back matter:** Cited theorems, Pattern atlas, Notation index, Exports (pointing to `Topology-II-Exports-v1.md`), Further reading.

**Running examples:**
1. **The circle:** $\pi_1$ (2.4, 4.5); covering and logarithms (3.1, 3.5); degree and winding number (3.7–3.8); $H_1$ (9.5); $H^1$ (12.5).
2. **$\mathbb{RP}^n$ and $\mathbb{RP}^\infty$:** cells (1.3); $\pi_1$ (5.2); homology (9.3); coefficients (11.4, 12.5); the ring $\mathbb Z/2[\alpha]/(\alpha^{n+1})$ (13.5); Borsuk–Ulam (13.6); $K(\mathbb Z/2,1)$ (19.1); Steenrod squares (20.3).
3. **$\mathbb{CP}^n$ and the Hopf map:** cells (1.3); homology (9.3); cohomology ring (13.5, 14.6); Hopf invariant (13.8); the Hopf fibration (17.4); $\operatorname{Sq}^2$ (20.4).
4. **Surfaces and the torus:** cells (1.3); $\pi_1$ (4.7); homology (9.3); cup products (13.4); Poincaré duality (14.5).

**Parts:**
- **Part I. Homotopy and coverings:** Chapters 1–6.
- **Part II. Homology:** Chapters 7–11.
- **Part III. Cohomology and duality:** Chapters 12–15.
- **Part IV. Homotopy theory:** Chapters 16–20.

## 5. Chapter-by-chapter outline

Notation in the lists below: **[E*n*]** marks a required export (section 8); *(CT x.y)* names a category theory problem this one re-proves or parallels; *(I.x.y)* names a Volume I problem used. Each entry gives the content the problem must carry. Wording, bridges and worked examples are for the drafting agent.

### Part I. Homotopy and coverings

#### Chapter 1. Homotopy and cell complexes (Hatcher, Ch. 0)

**Definitions:** homotopy, homotopy rel $A$, homotopy equivalence, deformation retraction, contractible; CW complex (inductive pushouts, weak topology), subcomplex, CW pair.

- **1.1 [Core: homotopy equivalence] ★★**
  - (a) Homotopy is an equivalence relation compatible with composition; the homotopy category (compare CT 2.9).
  - (b) Deformation retractions; $\mathbb R^n\setminus\{0\}\simeq S^{n-1}$; the Möbius band deformation retracts to its core circle.
  - (c) The mapping cylinder.
- **1.2 [Core: CW complexes] ★★**
  - (a) The inductive construction by pushouts (I.2.5, I.3.9).
  - (b) The weak topology; a compact subset meets only finitely many cells.
  - (c) CW complexes are Hausdorff, and even normal.
  - (d) Subcomplexes are closed.
- **1.3 [Application: the standard cell structures] ★★** $S^n$; $\mathbb{RP}^n$ and $\mathbb{RP}^\infty$ (one cell in each dimension); $\mathbb{CP}^n$ (cells in even dimensions); surfaces; the torus $T^n$; graphs.
- **1.4 [Core: operations on spaces] ★★** Products of CW complexes (finite case; one factor locally compact in general); quotients $X/A$; suspension, reduced suspension, cone, join, wedge, and smash product, each with a cell structure.
- **1.5 [Core: the homotopy extension property] ★★★**
  - (a) $(X,A)$ has the HEP iff $X\times\{0\}\cup A\times I$ is a retract of $X\times I$.
  - (b) CW pairs have the HEP: build the retraction cell by cell from $D^n\times I\to D^n\times\{0\}\cup S^{n-1}\times I$.
- **1.6 [Core: two criteria for homotopy equivalence] ★★★**
  - (a) If $(X,A)$ has the HEP and $A$ is contractible, then $X\to X/A$ is a homotopy equivalence.
  - (b) Attaching a cell along homotopic maps gives homotopy-equivalent spaces.
  - (c) Applications: collapsing a tree in a graph (forward to Chapter 6), and $S^2/S^0\simeq S^2\vee S^1$.
- **Exit.** Why does the weak topology matter? Give a space with the cells of a CW complex but the wrong topology, such as an infinite wedge of circles with the metric topology.

#### Chapter 2. The fundamental group

- **2.1 [Core: path homotopy and concatenation] ★★** **[E16]**
  - (a) Path homotopy is an equivalence relation.
  - (b) Concatenation is well defined on classes.
  - (c) Reparametrization.
  - (d) Associativity, units and inverses up to homotopy (CT 2.8).
- **2.2 [Core: the fundamental group and change of base point] ★★** **[E16]**
  - (a) $\pi_1(X,x)$ is a group.
  - (b) A path $\gamma$ gives an isomorphism $\pi_1(X,x)\cong\pi_1(X,y)$, and the dependence on $\gamma$ is conjugation.
  - (c) Functoriality.
  - (d) $\pi_1(X\times Y)\cong\pi_1(X)\times\pi_1(Y)$.
- **2.3 [Core: convex and star-shaped sets] ★** **[E16]** **Convex and star-shaped subsets of $\mathbb R^n$ are simply connected.**
- **2.4 [Core: homotopy invariance] ★★**
  - (a) Homotopic maps induce homomorphisms that differ by the change-of-base-point isomorphism.
  - (b) Homotopy equivalences induce isomorphisms.
  - (c) The fundamental groupoid, with the composition convention, and its relation to CT 2.8 and 2.9(d).
- **2.5 [Application: topological groups have abelian $\pi_1$] ★★** Eckmann–Hilton (CT 8.7).
- **Exit.** Which questions can $\pi_1$ not answer? For example: is $S^2$ contractible?

#### Chapter 3. Covering spaces, logarithms, and the circle

- **3.1 [Core: covering maps] ★** **[E18]**
  - (a) Definitions.
  - (b) Examples: $\mathbb R\to S^1$, $z\mapsto z^n$, and **$\exp:\mathbb C\to\mathbb C\setminus\{0\}$ is a covering map**.
  - (c) A local homeomorphism that is not a covering map.
- **3.2 [Core: path lifting] ★★** **[E17]** Unique path lifting, via a Lebesgue number (I.3.6).
- **3.3 [Core: homotopy lifting] ★★** **[E17]**
  - (a) Homotopies lift, on a fine grid.
  - (b) Paths homotopic rel endpoints have lifts with the same endpoint.
  - (c) $p_*$ is injective.
- **3.4 [Core: the lifting criterion] ★★★** **[E17]** For $Y$ path-connected and locally path-connected, $f$ lifts iff $f_*\pi_1(Y)\subseteq p_*\pi_1(E)$, and the lift is unique. In particular, **every map from a simply connected, locally path-connected space lifts**. Give a counterexample without local path-connectedness.
- **3.5 [Core: continuous logarithms, arguments and roots] ★★** **[E18]**
  - (a) **Every path in $\mathbb C\setminus\{0\}$ has a continuous logarithm along it, unique up to $2\pi ik$.**
  - (b) **A continuous map from a simply connected, locally path-connected space into $\mathbb C\setminus\{0\}$ has a continuous logarithm and continuous $n$-th roots.**
  - (c) There is no continuous logarithm on $\mathbb C\setminus\{0\}$.
- **3.6 [Core: $\pi_1(S^1)\cong\mathbb Z$] ★★** **[E20]** The degree of a loop by lifting; it is well defined, a homomorphism, and bijective.
- **3.7 [Core: degree of maps of the circle] ★★** **[E20]**
  - (a) Degree.
  - (b) **Homotopy invariance.**
  - (c) Multiplicativity.
  - (d) Classification of maps $S^1\to S^1$ up to homotopy.
  - (e) The relation to $f_*$ on $\pi_1$.
- **3.8 [Core: the winding number] ★★** **[E19]** Define $n(\gamma,a)$ by lifting $(\gamma-a)/|\gamma-a|$. Prove:
  - (a) **it is an integer;**
  - (b) **it is invariant under homotopy of closed paths in $\mathbb C\setminus\{a\}$;**
  - (c) **it is locally constant in $a$;**
  - (d) **it is $0$ on the unbounded component;**
  - (e) it is additive under concatenation, and the circle has winding number $1$ around each interior point.
- **3.9 [Two proofs: Brouwer's fixed point theorem in dimension two] ★★** **[E20]**
  - (a) *Combinatorial:* Sperner's lemma for triangles, plus compactness.
  - (b) *Functorial:* **there is no retraction $D^2\to S^1$**, by applying $\pi_1$ (CT 12.23(d)).
  - (c) Compare: which proof generalizes, and to what?
- **3.10 [Application: the fundamental theorem of algebra] ★★** **[E20]** By winding numbers on large and small circles (Analysis Book II gives the Liouville proof).
- **3.11 [Application: Borsuk–Ulam in dimension two] ★★★**
  - (a) There is no antipode-preserving map $S^2\to S^1$.
  - (b) Every map $S^2\to\mathbb R^2$ identifies some pair of antipodes.
  - (c) $S^2$ does not embed in $\mathbb R^2$.
  - (d) The ham sandwich theorem for two sets in the plane.
- **Exit.** Which results here used the group structure of $\pi_1$, and which used only lifting?

#### Chapter 4. Van Kampen's theorem

- **4.1 [Core: free groups, free products, presentations] ★★**
  - (a) Free groups and free products by their universal properties, and their construction by reduced words.
  - (b) Amalgamated products as pushouts of groups.
  - (c) Presentations $\langle S\mid R\rangle$.
- **4.2 [Core: the groupoid van Kampen theorem] ★★★** For $X=U\cup V$ open, the square of fundamental groupoids on all points is a pushout. Divide paths, then homotopies, using Lebesgue numbers (CT 12.4–12.5).
- **4.3 [Core: several base points] ★★★** Retractions onto $\Pi_1(W)_A$, and the pushout of the restricted groupoids.
- **4.4 [Core: the based Seifert–van Kampen theorem] ★★** For any open cover $\{U_\alpha\}$ by path-connected sets containing the base point, with path-connected pairwise and triple intersections: $\pi_1(X)$ is the free product of the $\pi_1(U_\alpha)$ modulo the relations from the pairwise intersections (Hatcher 1.20).
- **4.5 [Two proofs: $\pi_1(S^1)\cong\mathbb Z$] ★★★** (a) Lifting (3.6). (b) The groupoid van Kampen theorem with two base points. (c) Compare (CT 12.23).
- **4.6 [Core: attaching cells] ★★★**
  - (a) Attaching 2-cells kills the normal closure of the attaching loops.
  - (b) Cells of dimension $\ge3$ do not change $\pi_1$.
  - (c) $\pi_1$ of a CW complex is determined by its 2-skeleton.
  - (d) Every group is $\pi_1$ of a 2-complex.
- **4.7 [Application: spheres, wedges, surfaces, knots] ★★**
  - (a) $\pi_1(S^n)=0$ for $n\ge2$.
  - (b) Wedges of circles.
  - (c) $\pi_1(T^2)$; $\pi_1(\mathbb{RP}^2)$; the surface groups.
  - (d) The complement of a torus knot (Hatcher 1.24).
- **4.8 [Application: invariance of dimension in low dimensions] ★★** $\mathbb R^2\not\cong\mathbb R^n$ for $n\ne2$; distinguishing the surfaces by $\pi_1^{ab}$.
- **Exit.** Why does the based theorem need connected intersections, and what did the groupoid version gain?

#### Chapter 5. Classification of covering spaces

- **5.1 [Core: the fiber functor and monodromy] ★★** The right action on fibers; transitive iff $E$ is connected; stabilizers (CT 12.22).
- **5.2 [Core: deck transformations and group actions] ★★**
  - (a) Covering space actions and the coverings $X\to X/G$.
  - (b) $\operatorname{Aut}(E/X)\cong N(H)/H$; regular iff normal.
  - (c) $\pi_1(\mathbb{RP}^n)\cong\mathbb Z/2$ for $n\ge2$; lens spaces.
- **5.3 [Core: the universal cover] ★★★** (Challenge.) Semilocal simple connectivity, construction, simple connectivity, the deck action; the Hawaiian earring.
- **5.4 [Core: coverings are $\pi_1$-sets] ★★★** The equivalence with right $\pi_1$-sets via $S\times_G\widetilde X$ (CT 12.24).
- **5.5 [Transfer: the Galois correspondence for coverings] ★★** Subgroups, conjugacy classes and normal subgroups correspond to based, unbased and regular coverings (CT 5.8, 12.25).
- **Exit.** Compare 5.4 with induction of representations, $k[G]\otimes_{k[H]}V$ (CT 5.4).

#### Chapter 6. Graphs, free groups, and $K(G,1)$ spaces (Munkres Ch. 14; Hatcher 1.A–1.B)

- **6.1 [Core: graphs and trees] ★★**
  - (a) Graphs as 1-dimensional CW complexes.
  - (b) Maximal trees exist (Zorn; flag it).
  - (c) Trees are contractible.
- **6.2 [Core: $\pi_1$ of a graph is free] ★★** Collapse a maximal tree (1.6(a)); infinite wedges of circles, using compactness of loops (1.2(b)). For finite graphs, $\operatorname{rank}=1-\chi$.
- **6.3 [Core: coverings of graphs are graphs] ★**
- **6.4 [Two proofs: the Nielsen–Schreier theorem] ★★★**
  - (a) *Algebraic:* Schreier transversals and Schreier generators, with a reduction argument.
  - (b) *Topological:* 6.2, 6.3 and 5.4.
  - (c) Compare. Include the index formula $\operatorname{rank}=1+k(n-1)$.
- **6.5 [Application: subgroups of $F_2$] ★★**
  - (a) The commutator subgroup is free of infinite rank (the covering graph is the $\mathbb Z^2$ grid).
  - (b) $F_2$ contains free subgroups of every countable rank.
- **6.6 [Core: $K(G,1)$ spaces] ★★★**
  - (a) Existence, by attaching cells to kill higher homotopy (forward pointer; for now, construct via $\Delta$-complexes $EG\to BG$, compare CT 10.8(e) and 11.8).
  - (b) Uniqueness up to homotopy for CW complexes: maps into a $K(G,1)$ are determined by $\pi_1$ (Hatcher 1B.9).
  - (c) Graphs, surfaces other than $S^2$ and $\mathbb{RP}^2$, and $\mathbb{RP}^\infty$ are $K(G,1)$'s.
- **Exit.** Finite-dimensional $K(G,1)$'s force $G$ to be torsion-free: state this and point to 7.x for the proof (homology of a finite-dimensional complex versus $H_*(\mathbb{RP}^\infty)$).

### Part II. Homology

#### Chapter 7. Singular homology

- **7.1 [Core: chain complexes and the long exact sequence] ★★** Homology as a functor; chain homotopy; the connecting map; exactness (CT 10.1).
- **7.2 [Core: singular chains] ★★**
  - (a) Faces and $d^2=0$.
  - (b) Functoriality.
  - (c) $H_0=\mathbb Z[\pi_0^{\mathrm{path}}]$; the homology of a point (CT 12.16–12.17).
- **7.3 [Core: homotopy invariance] ★★★** The prism operator; homotopy equivalences induce isomorphisms.
- **7.4 [Core: relative homology] ★★** Relative chains; the long exact sequence of a pair; reduced homology; the long exact sequence of a triple.
- **Prerequisite problem: barycentric subdivision and small simplices (Challenge ★★★).**
  - (a) The subdivision operator is a natural chain map, chain homotopic to the identity.
  - (b) Diameters shrink by the factor $n/(n+1)$.
  - (c) $C^{\mathcal U}_\bullet\hookrightarrow C_\bullet$ induces isomorphisms on homology.
- **7.5 [Core: excision] ★★★**
  - (a) Excision.
  - (b) Its equivalent forms.
  - (c) Good pairs: $H_n(X,A)\cong\widetilde H_n(X/A)$; CW pairs are good pairs (1.5).
- **7.6 [Core: Mayer–Vietoris] ★★** The sequence, its naturality, and an explicit connecting map.
- **7.7 [Core: homology of spheres] ★★** $\widetilde H_k(S^n)$; generators via $(D^n,S^{n-1})$.
- **7.8 [Two proofs: Brouwer's fixed point theorem in every dimension] ★★★** **[E21]**
  - (a) *Combinatorial:* Sperner's lemma in dimension $n$, plus compactness.
  - (b) *Functorial:* no retraction $D^n\to S^{n-1}$, via $\widetilde H_{n-1}$.
  - (c) Compare. State exactly what each proof assumes; the exports table needs this.
- **7.9 [Core: degree of maps of spheres] ★★**
  - (a) A reflection has degree $-1$; the antipodal map has degree $(-1)^{n+1}$.
  - (b) A map with no fixed point is homotopic to the antipodal map.
  - (c) Local degree.
  - (d) Agreement with 3.7.
- **7.10 [Application: the hairy ball theorem] ★★** CT 12.29(e) and the geometry book cite this problem.
- **7.11 [Application: finite groups acting freely on $S^{2n}$] ★★** Only $\mathbb Z/2$ can act freely (Hatcher 2.29).
- **Exit.** Name the three properties of $H_*$ used in 7.7–7.11: homotopy invariance, exactness and excision.

#### Chapter 8. Homology in Euclidean space (Munkres Ch. 10; Hatcher 2.B)

- **8.1 [Application: invariance of dimension] ★★** Local homology $H_n(\mathbb R^n,\mathbb R^n\setminus\{0\})$.
- **8.2 [Core: complements of embedded disks and spheres] ★★★** $\widetilde H_*(S^n\setminus h(D^k))=0$; $\widetilde H_*(S^n\setminus h(S^k))$ is $\mathbb Z$ in degree $n-k-1$ (Hatcher 2B.1).
- **8.3 [Two proofs: the Jordan curve theorem] ★★★**
  - (a) *Via the fundamental group*, following Munkres §§61–63: arcs do not separate, simple closed curves separate into exactly two components, and the curve is the common boundary.
  - (b) *Via homology*: 8.2, which also gives the Jordan–Brouwer separation theorem in every dimension.
  - (c) Compare.
- **8.4 [Core: invariance of domain] ★★** An injective continuous map from an open subset of $\mathbb R^n$ to $\mathbb R^n$ is open. Corollaries: invariance of dimension again; a compact $n$-manifold does not embed in $\mathbb R^n$.
- **8.5 [Transfer: what separation theorems miss] ★★** The Alexander horned sphere: its complement need not be simply connected. State it and point to a picture or reference; do not prove it. Contrast with the Schoenflies theorem in the plane (cited, not used).
- **Exit.** Which parts of 8.3(b) generalize to $S^{n-1}\subseteq S^n$, and which fail?

#### Chapter 9. CW complexes and cellular homology

- **9.1 [Core: homology of skeleta] ★★** $H_k(X^n,X^{n-1})$ is free on the $n$-cells; $H_k(X^n)=0$ for $k>n$; $H_k(X^n)\to H_k(X)$ is an isomorphism for $k<n$; infinite complexes via compact supports.
- **9.2 [Core: the cellular chain complex] ★★★** The differential, $H^{CW}\cong H$, and the cellular boundary formula.
- **9.3 [Application: computations] ★★** $S^n$; $T^n$; surfaces; the Klein bottle; $\mathbb{RP}^n$; $\mathbb{CP}^n$; lens spaces.
- **9.4 [Core: the Euler characteristic] ★★** The cell count equals the alternating sum of Betti numbers; homotopy invariance; coverings multiply $\chi$; surfaces; a pointer to Gauss–Bonnet in the geometry book.
- **9.5 [Two proofs: $H_1$ is the abelianized fundamental group] ★★★** **[E22]**
  - (a) The Hurewicz map for any path-connected space (Hatcher 2A.1).
  - (b) Cellular, via 4.6.
  - (c) Compare.
- **9.6 [Transfer: what homology does not see] ★★** $T^2$ against $S^1\vee S^1\vee S^2$; a perfect fundamental group (state an example).
- **Exit.** Use 9.4 and 6.6 to finish the exit of Chapter 6: a finite-dimensional $K(G,1)$ forces $G$ to be torsion-free.

#### Chapter 10. Simplicial methods and the Lefschetz fixed point theorem

- **10.1 [Core: $\Delta$-complexes and simplicial homology] ★★** Definitions; simplicial homology of the torus and $\mathbb{RP}^2$.
- **10.2 [Core: simplicial equals singular] ★★★** Induction on skeleta with the five lemma (Hatcher 2.27).
- **Prerequisite problem: simplicial approximation (Challenge ★★★).** Finite simplicial complexes; the mesh of iterated subdivisions; the simplicial approximation theorem.
- **10.3 [Core: the Hopf trace formula] ★★** The alternating trace on chains equals the alternating trace on rational homology.
- **10.4 [Core: the Lefschetz fixed point theorem] ★★★** For retracts of finite simplicial complexes.
- **10.5 [Application: consequences of Lefschetz] ★★** Brouwer again; maps of spheres; if $\chi(X)\ne0$, every map homotopic to the identity has a fixed point; flows on surfaces; compare 7.10.
- **Exit.** Compare the three proofs of Brouwer now available (3.9, 7.8, 10.5).

#### Chapter 11. Homology with coefficients

- **11.1 [Core: Tor over $\mathbb Z$] ★★**
  - (a) Subgroups of free abelian groups are free (Zorn in general; flag it).
  - (b) Two-term resolutions.
  - (c) $\operatorname{Tor}(\mathbb Z/m,G)=G[m]$ (CT 10.4).
- **11.2 [Core: homology with coefficients] ★★** All the earlier properties carry over; cellular homology with coefficients.
- **11.3 [Core: the universal coefficient theorem for homology] ★★★** The short exact sequence, and why its splitting is not natural.
- **11.4 [Application: $\mathbb{RP}^n$ with coefficients $\mathbb Z$, $\mathbb Z/2$, $\mathbb Q$] ★★** Show where the Tor term appears.
- **11.5 [Core: the transfer for double covers] ★★** The transfer map and the Gysin-type exact sequence with $\mathbb Z/2$ coefficients (Hatcher 2B, before 2B.6). Used in 13.6.
- **Exit.** Which homology groups with field coefficients determine the integral ones, and which do not?

### Part III. Cohomology and duality

#### Chapter 12. Cohomology and universal coefficients

- **12.1 [Core: Ext over $\mathbb Z$] ★★** $\operatorname{Ext}(\mathbb Z/m,G)=G/mG$; Ext vanishes on free groups; extensions (CT 10.5).
- **12.2 [Core: singular cohomology] ★★** Cochains; the long exact sequences; homotopy invariance, excision and Mayer–Vietoris by dualizing; cellular cohomology.
- **12.3 [Core: the universal coefficient theorem for cohomology] ★★★**
- **12.4 [Core: the cohomology axioms] ★★** The Eilenberg–Steenrod axioms for homology and for cohomology. Singular theory satisfies them; uniqueness on finite CW complexes in outline.
- **12.5 [Application: computations] ★★** $\mathbb{RP}^n$ with three coefficient groups, surfaces, lens spaces.
- **Exit.** Cohomology has the same information as homology for finite complexes (by universal coefficients) and more structure (the next chapter). Which structure?

#### Chapter 13. Cup products and cohomology rings

- **13.1 [Core: the cup product] ★★** Definition; the Leibniz rule; associativity and unit; naturality; relative cup products.
- **13.2 [Core: graded commutativity] ★★★** The chain map that reverses vertex order (Hatcher 3.14). *(Challenge parts allowed.)*
- **13.3 [Core: cross products and the Künneth formula] ★★★** For CW complexes with a field $F$ (or free groups in one factor): $H^*(X\times Y)\cong H^*(X)\otimes H^*(Y)$. Use a Leray–Hirsch-type induction on cells (Hatcher 3.15–3.16).
- **13.4 [Two proofs: cup products on the torus] ★★**
  - (a) *Cochain proof:* explicit real-valued cocycles from lifts to $\mathbb R^2$ evaluated on the two-triangle cycle.
  - (b) *Künneth:* 13.3.
  - (c) Compare. Also: $T^2$ and $S^1\vee S^1\vee S^2$ have different rings; surfaces of genus $g$.
- **13.5 [Core: the rings of $\mathbb{RP}^n$, $\mathbb{RP}^\infty$, $\mathbb{CP}^n$] ★★★** $H^*(\mathbb{RP}^n;\mathbb Z/2)=\mathbb Z/2[\alpha]/(\alpha^{n+1})$ and $H^*(\mathbb{CP}^n)=\mathbb Z[\beta]/(\beta^{n+1})$. Use the induction of Hatcher 3.12. Alternatively prove the $\mathbb{CP}^n$ case by Poincaré duality later (14.6) and give both routes, cross-referenced.
- **13.6 [Two proofs: the Borsuk–Ulam theorem] ★★★**
  - (a) *Homology with $\mathbb Z/2$ coefficients and the transfer* (11.5; Hatcher 2B.6).
  - (b) *The cohomology ring of $\mathbb{RP}^n$* (13.5).
  - (c) Compare with 3.11. Corollaries: the ham sandwich theorem, and that $S^n$ is not covered by $n+1$ closed sets none containing antipodes (Lusternik–Schnirelmann).
- **13.7 [Application: maps between projective spaces] ★★** There is no retraction $\mathbb{RP}^n\to\mathbb{RP}^{n-1}$; every map $\mathbb{RP}^n\to\mathbb{RP}^m$ with $m<n$ is zero on $H^1(-;\mathbb Z/2)$; division algebras on $\mathbb R^n$ force $n$ to be a power of $2$ (Hatcher 3.?, the $\mathbb{RP}^{n-1}$ argument).
- **13.8 [Core: the Hopf invariant] ★★★** The definition via the cup square in the mapping cone; additivity; the Hopf map has Hopf invariant $1$; Hopf invariant one forces an even dimension; $H(f)$ is $0$ for odd $n$ and attains $2$ for even $n$ (Hatcher 4B).
- **Exit.** Which question about $S^{2n-1}\to S^n$ does the cup product answer, and which needs Steenrod squares (Chapter 20)?

#### Chapter 14. Manifolds and Poincaré duality

- **14.1 [Core: local orientations] ★★** Topological manifolds; local homology; orientations; the orientation double cover; $R$-orientability; every manifold is $\mathbb Z/2$-orientable.
- **14.2 [Core: the fundamental class] ★★★** For a closed $n$-manifold: $H_n(M;R)\cong R$ iff $R$-orientable; $H_i(M)=0$ for $i>n$ (Hatcher 3.26, using the Mayer–Vietoris induction lemma).
- **14.3 [Core: the cap product] ★★** Definition, naturality, and the projection formula.
- **14.4 [Core: Poincaré duality] ★★★** $D=[M]\cap-:H^k(M;R)\to H_{n-k}(M;R)$ is an isomorphism for closed $R$-orientable $M$. Use cohomology with compact supports and the Mayer–Vietoris induction (Hatcher 3.30–3.35).
- **14.5 [Application: consequences] ★★** The cup product pairing is nonsingular over a field; odd-dimensional closed manifolds have $\chi=0$; surfaces revisited; the signature; $H_1$ and $H^{n-1}$ torsion.
- **14.6 [Two proofs: the cohomology ring of $\mathbb{CP}^n$] ★★★** (a) The cell-by-cell induction (13.5). (b) Poincaré duality with induction on $n$ (Hatcher 3.12, the duality proof). (c) Compare.
- **14.7 [Transfer: Poincaré duality two ways across the series] ★★** Compare with de Rham Poincaré duality in the geometry book: what is lost and gained by working smoothly. This is a discussion problem with pointers, not a proof.
- **Exit.** Why do non-orientable manifolds satisfy duality with $\mathbb Z/2$ coefficients but not with $\mathbb Z$ coefficients?

#### Chapter 15. Duality in Euclidean space and nonembedding

- **15.1 [Core: Alexander duality] ★★★** $\widetilde H_i(S^n\setminus K)\cong\widetilde H^{n-i-1}(K)$ for $K$ compact and locally contractible (Hatcher 3.44). Recover 8.2.
- **15.2 [Core: Lefschetz duality] ★★** For compact manifolds with boundary (Hatcher 3.43, the outline allowed).
- **15.3 [Application: nonembedding theorems] ★★** Closed non-orientable surfaces do not embed in $\mathbb R^3$; $\mathbb{RP}^{2k}$ does not embed in $\mathbb R^{2k+1}$; a compact hypersurface separates $\mathbb R^n$ into two pieces.
- **15.4 [Application: linking number] ★★** Linking of disjoint circles in $\mathbb R^3$ via Alexander duality; the Hopf link. Compare with the winding number (3.8).
- **Exit.** Contrast Alexander duality with the horned sphere (8.5): what does homology see, and what does $\pi_1$ see?

### Part IV. Homotopy theory

#### Chapter 16. Higher homotopy groups

- **16.1 [Core: homotopy groups] ★★** $\pi_n$ via cubes and via spheres; abelian for $n\ge2$ (Eckmann–Hilton, CT 8.7); the action of $\pi_1$; $\pi_n$ of products and of coverings; $\pi_n(S^1)=0$ for $n\ge2$.
- **16.2 [Core: relative homotopy groups and the long exact sequence] ★★** The compression criterion.
- **Prerequisite problem: cellular approximation (Challenge ★★★).** Every map of CW complexes is homotopic rel a subcomplex to a cellular map (Hatcher 4.8).
- **16.3 [Core: consequences of cellular approximation] ★★** $\pi_k(S^n)=0$ for $k<n$; $\pi_k(X^{n})\to\pi_k(X)$ is an isomorphism for $k<n$ and onto for $k=n$; $(X,X^n)$ is $n$-connected.
- **16.4 [Core: Whitehead's theorem] ★★★** A weak equivalence of CW complexes is a homotopy equivalence; inclusions of subcomplexes first (the compression lemma), then mapping cylinders.
- **16.5 [Core: CW approximation] ★★★** Every space is weakly equivalent to a CW complex; building complexes with prescribed homotopy groups.
- **16.6 [Transfer: weak equivalence is not homotopy equivalence] ★★** The Warsaw circle against a point.
- **Exit.** Whitehead needs a map. Give two CW complexes with isomorphic homotopy groups that are not homotopy equivalent (state: $\mathbb{RP}^2\times S^3$ against $S^2\times\mathbb{RP}^3$, Hatcher Example 4.35), and use homology to tell them apart.

#### Chapter 17. Fibrations and fiber bundles

- **17.1 [Core: the homotopy lifting property] ★★** Hurewicz and Serre fibrations; coverings are fibrations; the path-loop fibration $PX\to X$ with fiber $\Omega X$ (compact-open topology, I.14.3).
- **17.2 [Core: the long exact sequence of a fibration] ★★★** Via relative homotopy groups (16.2); consequences: $\pi_n(\Omega X)\cong\pi_{n+1}(X)$ (compare CT 8.9).
- **17.3 [Core: fiber bundles are fibrations] ★★★** Bundles over CW bases have the homotopy lifting property for CW pairs, proved cell by cell (Hatcher 4.48). **Theorem (cited):** bundles over paracompact bases (Hatcher §4.2).
- **17.4 [Application: Hopf fibrations and Lie groups] ★★**
  - (a) $S^1\to S^3\to S^2$ and $S^1\to S^{2n+1}\to\mathbb{CP}^n$; hence $\pi_3(S^2)\cong\pi_3(S^3)$ and $\pi_k(\mathbb{CP}^n)$.
  - (b) $SO(n)\to SO(n+1)\to S^n$ and low-dimensional $\pi_1$ of rotation groups.
  - (c) The quaternionic Hopf fibration, stated.
- **17.5 [Core: fibrations and homology, lightly] ★★** The Leray–Hirsch theorem (Hatcher 4D.1) for bundles with a cohomology extension of the fiber. The Serre spectral sequence: mentioned only, with a pointer.
- **Exit.** Which Hopf-fibration facts follow only from the long exact sequence, and which need $\pi_3(S^3)\cong\mathbb Z$ (Chapter 18)?

#### Chapter 18. Excision, suspension, and the Hurewicz theorem

- **Prerequisite problem: excision for homotopy groups (Challenge ★★★).** The Blakers–Massey statement in Hatcher's form, 4.23, with its proof outlined in guided steps.
- **18.1 [Core: the Freudenthal suspension theorem] ★★★** $\pi_k(S^n)\to\pi_{k+1}(S^{n+1})$ is an isomorphism for $k<2n-1$ and onto for $k=2n-1$; stable homotopy groups (Hatcher 4.24).
- **18.2 [Core: $\pi_n(S^n)\cong\mathbb Z$, by degree] ★★** Via Freudenthal and $\pi_1(S^1)$; the Hopf degree theorem for maps $S^n\to S^n$.
- **18.3 [Core: the Hurewicz theorem] ★★★** For $(n-1)$-connected $X$ with $n\ge2$, $\pi_n(X)\cong H_n(X)$; the relative version (Hatcher 4.32, 4.37). Compare 9.5 for $n=1$.
- **18.4 [Application: Whitehead plus Hurewicz] ★★** A map of simply connected CW complexes that is an isomorphism on homology is a homotopy equivalence; a simply connected homology sphere is homotopy equivalent to a sphere.
- **18.5 [Application: the first stable stem] ★★** $\pi_3(S^2)\cong\mathbb Z$, generated by the Hopf map (17.4 and 18.2); $\pi_{n+1}(S^n)$ is a quotient of $\mathbb Z/2$ for $n\ge3$. The nontriviality comes in 20.4.
- **Exit.** What did homology fail to see in 16.6 and in the Hopf map, and what does Hurewicz say exactly in the first nontrivial degree?

#### Chapter 19. Eilenberg–MacLane spaces and representability

- **19.1 [Core: $K(G,n)$ spaces] ★★★** Construction by attaching cells; uniqueness up to homotopy among CW complexes; examples $K(\mathbb Z,1)=S^1$, $K(\mathbb Z/2,1)=\mathbb{RP}^\infty$, $K(\mathbb Z,2)=\mathbb{CP}^\infty$.
- **19.2 [Core: the extension lemma] ★★** Extending maps over cells when the obstructions vanish (Hatcher 4.7). This is a gentle first look at obstruction theory.
- **19.3 [Core: cohomology is representable] ★★★** $[X,K(G,n)]\cong H^n(X;G)$ for CW complexes $X$ (Hatcher 4.57), via the fundamental class. **Theorem (cited):** Brown representability (Hatcher 4E), mentioned only.
- **19.4 [Transfer: cohomology operations] ★★** Operations $H^m(-;G)\to H^n(-;H)$ correspond to $H^n(K(G,m);H)$, by Yoneda (CT 3.5). The cup square is an example.
- **19.5 [Application: classifying spaces, lightly] ★★** $H^1(X;\mathbb Z/2)$ classifies double covers, as $[X,\mathbb{RP}^\infty]$; $H^2(X;\mathbb Z)$ classifies complex line bundles (stated and connected to the geometry book); $BG$ from CT 11.8.
- **Exit.** Which cohomology operations exist from $H^n(-;\mathbb Z/2)$ to itself in degree $n+1$? Name the answer ($\operatorname{Sq}^1$, the Bockstein) and set up Chapter 20.

#### Chapter 20. Steenrod squares

- **20.1 [Core: the axioms] ★★** Naturality; additivity; $\operatorname{Sq}^0=1$; $\operatorname{Sq}^n x=x^2$ for $\deg x=n$; $\operatorname{Sq}^i x=0$ for $i>\deg x$; the Cartan formula; stability under suspension. **Theorem (cited)** (existence; Hatcher §4.L or Bredon VII). Optionally, give the construction as a guided Challenge outline with the hard steps cited.
- **20.2 [Core: $\operatorname{Sq}^1$ is the Bockstein] ★★** The Bockstein for $0\to\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/2\to0$; computation on $\mathbb{RP}^2$.
- **20.3 [Core: Steenrod squares on projective spaces] ★★** $\operatorname{Sq}^i\alpha^k=\binom ki\alpha^{k+i}$ on $\mathbb{RP}^\infty$, by the Cartan formula; the same on $\mathbb{CP}^\infty$.
- **20.4 [Application: $\operatorname{Sq}^2$ detects the suspended Hopf map] ★★** On the mapping cone of $\Sigma^k\eta$, $\operatorname{Sq}^2\ne0$. Hence $\pi_{n+1}(S^n)\cong\mathbb Z/2$ for $n\ge3$, completing 18.5.
- **20.5 [Application: Hopf invariant one] ★★★** Hopf invariant one in dimension $n$ forces $n$ to be a power of $2$: use $\operatorname{Sq}^n$ on the mapping cone. **Theorem (cited):** the Adem relations, and Adams's theorem that only $n=2,4,8$ occur, mentioned only.
- **20.6 [Application: nonexistence via squares] ★★** $\mathbb{CP}^2$ is not a suspension; maps between Moore spaces; the cup square is zero but $\operatorname{Sq}$ is nonzero on a space where products vanish (an example from Hatcher 4L).
- **Exit.** What would a spectral sequence add? Give pointers to the Serre spectral sequence and to $H^*(K(\mathbb Z/2,n))$ (cited), for further study.

## 6. Cited theorems (target list; keep it short)

| Theorem | Used in | Reference |
|---|---|---|
| Zorn's lemma (axiom) | 6.1, 11.1 | — |
| Fiber bundles over paracompact bases are fibrations | 17.3 | Hatcher §4.2 |
| Brown representability (mentioned only) | 19.3 | Hatcher §4.E |
| Existence of Steenrod squares (the construction may be outlined instead) | 20.1 | Hatcher §4.L; Bredon VII |
| Adem relations; Adams's Hopf invariant one theorem (mentioned only) | 20.5 | Hatcher §4.L, 4B |
| The Serre spectral sequence; $H^*(K(\mathbb Z/2,n))$ (pointers only) | 17.5, Exit 20 | Hatcher, *Spectral Sequences*; McCleary |

The drafting agents must check every Hatcher and Bredon section or theorem number cited in this outline against the books before publishing. Numbers marked "?" or given from memory are provisional.

## 7. Imported results and mapping tables

**Imported from Volume I.** The introduction gets a table with the exact statement and Volume I number of each result used:
- quotients and adjunction spaces (I.2.3, I.2.5);
- compactness and Lebesgue numbers (I.3.4–3.6);
- quotient recognition and finite cells (I.3.8–3.9);
- quotients by closed relations (I.11.8);
- partitions of unity (I.12.5);
- LCH spaces (I.13);
- the compact-open topology and the exponential law (I.14.3).

Use the confirmed Volume I numbers from its ledger.

**Category theory book → this volume:**

| CT v3 | Here |
|---|---|
| 2.8, 2.9 | 1.1, 2.1–2.4 |
| 8.7, 8.9 | 2.5, 16.1, 17.2 |
| 10.1, 10.4, 10.5, 10.8(e) | 7.1, 11.1, 12.1, 6.6 |
| 11.8 | 6.6, 19.5 |
| 12.4–12.6, the van Kampen prerequisite | 4.2–4.4 |
| 12.16–12.17 | 7.2 |
| 12H prerequisites, 12.22–12.25 | 3.2–3.4, 5.1–5.5 |
| 12.23(d) | 3.9 |
| 12.29(e) (hairy ball, cited there) | 7.10 |

## 8. Exports to the analysis series (provisional)

Volume II owns **E16–E22**. After the Part I editor pass, the final assembly agent (or the Part I editor, so that Analysis Book II is not kept waiting) publishes `Topology-II-Exports-v1.md` in the format of the requirements file.

| Export | Provisional location | Consumed by |
|---|---|---|
| E16 Path homotopy; $\pi_1$; change of base point; star-shaped sets simply connected | 2.1–2.3 | II.8 |
| E17 Path lifting, homotopy lifting, lifting criterion | 3.2–3.4 | II.8 |
| E18 $\exp$ is a covering; logarithms along paths and on simply connected, locally path-connected spaces; $n$-th roots | 3.1, 3.5 | II.8 |
| E19 Winding number, topological definition, with its four properties | 3.8 | II.8 |
| E20 $\pi_1(S^1)\cong\mathbb Z$; degree on $S^1$; no retraction $D^2\to S^1$; topological FTA | 3.6, 3.7, 3.9, 3.10 | II.7 |
| E21 Brouwer in every dimension (singular homology; Sperner also given) | 7.8 | IV.19E |
| E22 $H_1\cong\pi_1^{ab}$ | 9.5 | II.8 (optional) |

**Tell the analysis agent** that E16–E22 now come from Volume II and E1–E15 from Volume I. The requirements file assumed a single topology book.

## 9. Drafting procedure

Follow section 9 of the Volume I outline, with these differences:

- **One chapter per session, in order:** Chapters 1 through 20.
- **Editor passes** after Part I (Chapters 1–6), Part II (7–11), Part III (12–15) and Part IV (16–20).
- **The ledger** is `Topology-Through-Problems-II-Ledger-v1.md`.
- **Do not wait for Volume I** to finish before starting Volume II, except for the Volume I numbers in the imports table, which the final assembly agent fills in from Volume I's ledger.

## 10. Solutions

Same as Volume I, section 10: batches of 2–3 chapters, with errata recorded rather than papered over, in `Topology-Through-Problems-II-Errata-Batch-v1.md`. There is no external companion for this volume.

## 11. Decisions (settled with the author)

1. **Coverage:** Hatcher Chapters 0–4 core plus selected additional topics; Bredon VII homotopy theory; Steenrod squares.
2. **Applications:** placed next to the theory they use, as in Munkres. This includes Lefschetz, Jordan and invariance of domain, graphs and free groups, Borsuk–Ulam, and the Hopf fibration and invariant.
3. **The cohomology rings of $\mathbb{RP}^n$ and $\mathbb{CP}^n$ are included and proved** (13.5, 14.6).
4. **Differential topology** belongs to the geometry book. Poincaré duality appears in both books, by different methods (14.7).
