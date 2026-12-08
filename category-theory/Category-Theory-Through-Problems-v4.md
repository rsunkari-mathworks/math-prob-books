# Category Theory Through Problems

*A problem book for advanced undergraduates and beginning graduate students*

## Introduction

### Goal: build the theory while doing mathematics

This book teaches category theory as a way to solve mathematical problems, not as a vocabulary to memorize before seeing applications. It is written for advanced undergraduates and beginning graduate students. A short opening toolkit introduces proof techniques. Algebra, topology, field theory, and analysis prerequisites appear as short problems just before the problems that use them, so a reader who has never seen (or has forgotten) Galois theory, covering spaces, or metric completion can still follow. The categorical results form a single proof sequence, while several areas of mathematics develop in parallel. The goal is to know not only how to prove a theorem about limits or adjoints, but also how to recognize when it explains a construction you are already using.

Representation theory begins with group actions and their linearizations in the opening problems of Chapter 1. The reader linearizes an action, recognizes intertwiners as natural transformations, computes invariants and coinvariants, and constructs induction by change of scalars. Kan extensions later give a second construction of the very same induction functor. Tensor products follow a similar arc: construct them from bilinear maps, derive tensor–Hom, see where exactness fails, and return to tensor for Tor, Ext, monoidal closedness, and affine fiber products. Dense inclusions, ring localization, free paths, and the double dual each illuminate a different point and return when the later theory can explain more.

### Two proofs of the same theorem

The book's central claim is that categorical arguments are already present throughout mathematics. The most direct way to test that claim is to prove a familiar theorem twice. Problems labeled **Two proofs** ask for (a) a traditional proof, (b) a categorical proof, and (c) a comparison: which hypotheses each proof really used, which proof transfers to another setting, and what each one hides.

Here is the pattern in miniature. Suppose $P$ and $P'$ are two sets, each equipped with maps to $X$ and $Y$, such that pairs of maps $Z\to X$, $Z\to Y$ correspond bijectively to maps $Z\to P$ (and likewise for $P'$).

- *Traditional:* identify both $P$ and $P'$ with the set of ordered pairs by evaluating on one-point sets $Z$, and check that the resulting bijection respects the projections.
- *Categorical:* apply the defining property of $P$ to the two projections of $P'$, and the property of $P'$ to those of $P$. The two composites $P\to P'\to P$ and $P'\to P\to P'$ are maps compatible with the projections, as are the identities, so by uniqueness they *are* the identities.

The second proof never mentions elements. That is why it works verbatim for groups, spaces, modules, and every later universal construction in the book. The first proof explains what the object actually is. Neither replaces the other. Some comparisons (Maschke's theorem in the Two proofs problem 6.4, and the discussion of the snake lemma in 6.6(d)) are cases where the traditional argument is shorter, and the comparison asks you to say why.

### Structure: definitions, proofs, and transfer

A chapter begins with the definitions needed for its problems and introduces specialized background where it is first used.

- **Core problems** construct objects and prove the results that later problems depend on.
- **Transfer problems** ask you to recognize the same structure in a different subject, or to find the precise reason an analogy breaks.
- **Two proofs** problems prove a known theorem traditionally and categorically, then compare.
- **Extension problems** pursue a deeper result without making it a prerequisite for the main sequence.
- **Prerequisite problems** build the background from another subject that the next problem needs.

Exit problems connect chapters; capstones combine several techniques to prove a result in another field.

**Challenge prerequisites and cited theorems.** Background results are proved in prerequisite problems wherever that is possible within the book. A prerequisite problem marked **Challenge** proves a genuinely hard theorem (Urysohn's lemma, the Nullstellensatz, the existence of a universal cover); you may read its statement, use the result, and return to the proof later. The few results that need more machinery than the book develops are stated as **Theorem (cited)** with a reference. Nothing else is assumed.

**Difficulty.** ★ marks a direct verification, ★★ a proof needing one real idea, and ★★★ a multi-step argument where a hint may be worthwhile. Long problems are split into lettered parts so that they can be assigned and checked piece by piece.

**Hints and solutions.** These are in a separate companion file, *Hints and Condensed Solutions*, which covers every non-routine problem and every Two proofs problem.

### Roadmap: what the chapters build

**[Opening toolkit](#chapter-0).** Practice reading compositions and proving that a formula descends through a quotient.

#### Part I. From concrete examples to universal problems

- **[1. Categories and duality](#chapter-1).** Build categories from preorders, monoids, graphs, and familiar mathematical objects. Test monic, epic, and split maps in sets, topology, and rings. Split idempotents and move from group actions and stabilizers to permutation representations. The characteristic-two example plants a question about splitting that Chapter 6 answers.
- **[2. Functors, naturality, and equivalence](#chapter-2).** Extend assignments on graph generators to functors. Describe quiver representations as diagrams and group representations as both functors and modules. Compare dualization with the natural double-dual map, compare vector spaces with matrices, build the fundamental groupoid, and form the homotopy category.
- **[3. Representability and Yoneda](#chapter-3).** Find objects that classify group elements, ring idempotents, and fixed vectors. Construct module tensor products as representing objects for bilinear maps. Prove Yoneda; obtain Cayley's theorem, the functor-of-points description of $\operatorname{GL}_n$ and $\det$, and Cantor's diagonal argument as categorical consequences.

#### Part II. Compatibility, adjunctions, and exactness

- **[4. Limits and colimits](#chapter-4).** Build products, equalizers, pullbacks, and their duals; construct small limits, paste pullbacks, and compute limits of diagrams pointwise. Prove the Chinese remainder theorem as a pullback. Compare meets, gluing, compatible residues, invariants, and coinvariants. Distinguish preserving, reflecting, and creating a limit.
- **[5. Adjunctions](#chapter-5).** Derive the unit, counit, and triangles from natural hom-set bijections. Work through Galois connections, tensor–Hom, and both adjoints to scalar restriction. Specialize to induction and coinduction. Prove the fundamental theorem of Galois theory twice, and construct metric completion as a reflection.
- **[6. Exactness and splitting](#chapter-6).** Develop exact sequences in modules and quiver representations, then extract the abelian-category axioms. Apply tensor and Hom to the same short exact sequence over the integers and locate their different failures. Prove Maschke's theorem, revisit the nonsplit characteristic-two representation, and build the snake and five lemmas.

#### Part III. Algebraic structure, local data, and derived functors

- **[7. Monads](#chapter-7).** Derive monads from adjunctions, recover monoids, modules, and group actions as algebras, and construct the Kleisli and Eilenberg–Moore categories. Meet probability as a monad. Compare monads on posets with closure operators and work through a guided monadicity theorem.
- **[8. Monoidal and closed categories](#chapter-8).** Abstract associativity, symmetry, and units from tensor products the reader already knows. Build the diagonal tensor product of representations, compute characters as categorical traces, interpret Heyting implication as a right adjoint, prove Eckmann–Hilton, find exactly where the exponential law fails for spaces, and use the part that survives to prove the suspension–loop adjunction.
- **[9. Filtered colimits, ends, and coends](#chapter-9).** Prove eventual equality and use it to show that filtered colimits commute with finite limits in sets and are exact in modules. Reprove flatness of localization this way. Use finality to compute stalks. Express natural transformations by ends and balanced tensor products by coends.
- **[10. Resolutions, Tor, and Ext](#chapter-10).** Construct projective resolutions, prove comparison up to homotopy, and use the earlier failure-of-exactness example to compute Tor and Ext. Classify extensions by $\operatorname{Ext}^1$, compute a periodic resolution in modular representation theory, connect group cohomology to derived invariants, and recognize the bar resolution as the chains on a nerve.

#### Part IV. Synthesis and applications

- **[11. Kan extensions](#chapter-11).** Construct left and right Kan extensions by comma-category formulas. Recover ordinary limits and colimits, then derive induction and coinduction by changing the indexing category instead of changing scalars. Use density to express presheaves as colimits of representables, and build geometric realization as a left Kan extension adjoint to the singular-simplices functor.
- **[12. Capstones](#chapter-12).** Compare ordinary and modular permutation representations; prove the van Kampen pushout for fundamental groupoids; characterize sheaf gluing; compute an affine fiber product with a nonreduced fiber; recover compact Hausdorff spaces as ultrafilter algebras and build the Stone–Čech compactification; construct singular homology in degree zero; prove finite Stone and Pontryagin duality; classify covering spaces by $\pi_1$-sets, recovering a Galois correspondence with no fields in sight; and treat smooth manifolds as local data, from the chain rule as functoriality to the de Rham complex as a fine resolution.

### Five examples worth following across chapters

1. **The characteristic-two swap:** [Chapter 1](#chapter-1) finds the unique invariant line. [Chapter 6](#chapter-6) explains why it has no invariant complement. [Chapter 10](#chapter-10) detects the nonsplit extension as a nonzero class in $\operatorname{Ext}^1$.
2. **The tensor product:** The [opening toolkit](#toolkit-factor) proves how maps descend through relations. [Chapter 3](#chapter-3) uses that technique to construct tensor. [Chapter 5](#chapter-5) identifies its right adjoint. [Chapters 6](#chapter-6) and [10](#chapter-10) show and measure its failure to preserve injections. [Chapter 12](#chapter-12) asks what happens when the tensor of commutative algebras describes a geometric fiber.
3. **Induction:** [Chapter 1](#chapter-1) linearizes a coset action. [Chapter 5](#chapter-5) constructs induction for arbitrary subgroup representations, proves reciprocity, and proves transitivity twice. [Chapter 11](#chapter-11) obtains the same functor by extending a diagram.
4. **Galois correspondences:** [Chapter 5](#chapter-5) proves that images and preimages, closure, and the field-theoretic Galois correspondence are all adjunctions between posets. [Chapter 7](#chapter-7) recovers closure operators as monads, [Chapter 8](#chapter-8) Heyting implication as a right adjoint, and [Chapter 12](#chapter-12) finds the same correspondence between covering spaces and subgroups of $\pi_1$, and between finite Boolean algebras and finite sets.
5. **The circle:** [Chapter 2](#chapter-2) builds the fundamental groupoid and the homotopy category. [Chapter 4](#chapter-4) builds $S^1$ as a coequalizer and spheres as pushouts. [Chapter 8](#chapter-8) shows that loops in a topological group commute and that loops are adjoint to suspension. [Chapter 12](#chapter-12) computes $\pi_1(S^1)$ twice, deduces Brouwer's theorem in dimension two by applying a functor to a retraction, and computes $H^1_{dR}(S^1)$ with the same two-arc cover. The companion *Topology Through Problems, Volume II* continues the story through homology.

### How the mathematical strands develop in parallel

| Strand | Starting point | Later payoff |
|---|---|---|
| Representation theory | Actions, stabilizers, permutation representations | Induction and coinduction, Maschke’s theorem, modular extensions, group cohomology |
| Linear and commutative algebra | Duals, idempotents, localization, universal bilinear maps | Tensor–Hom, change of scalars, flatness, Chinese remainder theorem, affine fiber products |
| Field theory and Galois theory | Field extensions, degree, automorphisms | Galois connection, fundamental theorem, covering-space analogue |
| Order and logic | Preorders and monotone maps | Galois connections, closure operators, Heyting implication, the diagonal argument |
| Topology and convergence | Continuous bijections, dense inclusions, initial and final topologies | Gluing, ultrafilter convergence, compact Hausdorff spaces, Stone–Čech, Stone duality |
| Analysis and probability | Metric spaces, Cauchy sequences, finite distributions | Completion as a reflection, Markov kernels as Kleisli maps |
| Graphs and combinatorics | Paths, generators, and relations | Quiver representations, pointwise exactness, the nerve |
| Homological algebra | Kernels, cokernels, and nonsplit sequences | Snake and five lemmas, resolutions, Tor, Ext, extension classes |
| Algebraic topology | Paths, endpoint-fixed homotopies, cells as pushouts | Homotopy category, Eckmann–Hilton, suspension and loops, nerves and realization, van Kampen, covering spaces, Brouwer in dimension two |
| Sheaves and affine geometry | Restrictions of functions and localization | Stalks, local-to-global tests, affine fiber products and nonreduced fibers |

### Prerequisite index

| If you need to recall… | Go to… |
|---|---|
| Compositions, factoring through classes, generated equivalence relations | [Opening toolkit](#chapter-0) |
| Groups and homomorphisms | [Chapter 1: familiar categories](#prep-groups) |
| Continuity, discrete and indiscrete spaces, density, Hausdorff, the topology of $\mathbb R^n$ | [Chapter 1: isomorphisms](#prep-top) |
| Cosets and choice of representatives | [Chapter 1: transitive actions](#prep-cosets) |
| Rings, fractions, and the localization mapping property | [Chapter 1: epimorphisms](#prep-localization) |
| Field characteristic and cyclic groups | [Chapter 1: invariant complements](#prep-characteristic) |
| Module actions, quotients, and maps out of $R/I$ | [Chapter 2: representations as modules](#prep-modules) |
| Products with $[0,1]$, disks and spheres, the pasting lemma | [Chapter 2: paths and homotopy](#prep-pasting) |
| Free modules and generators and relations | [Chapter 3: tensor products](#prep-free) |
| Polynomial rings, Gauss's lemma, irreducibility of $\det$ | [Chapter 3: functors of points](#prep-polynomial) |
| Cardinality, Schröder–Bernstein, the classical diagonal argument | [Chapter 3: diagonal arguments](#prep-diagonal) |
| Subspace and quotient continuity tests | [Chapter 4: topologies from maps](#prep-top-maps) |
| Sums and intersections of ideals, Bézout | [Chapter 4: Chinese remainder](#prep-ideals) |
| Finite-coordinate product opens | [Chapter 4: finite observations](#prep-product) |
| Normal subgroups, quotient groups, and abelianization | [Chapter 5: first adjunctions](#prep-group-quotient) |
| Field extensions, degree, tower law, automorphisms | [Chapter 5: fields](#prep-fields) |
| Dedekind independence and Artin's theorem | [Chapter 5: fixed fields](#prep-artin) |
| Splitting fields, extension of isomorphisms, Galois extensions | [Chapter 5: Galois extensions](#prep-galois) |
| Maximal ideals via Zorn, Hilbert's Nullstellensatz | [Chapter 5: Nullstellensatz](#prep-nullstellensatz) |
| Metric spaces, Cauchy sequences, completeness of $\mathbb R$ | [Chapter 5: metric spaces](#prep-metric) |
| Finite probability distributions and Markov chains | [Chapter 7: probability](#prep-probability) |
| Trace, basis independence, tensor bases | [Chapter 8: traces](#prep-trace) |
| Homotopy groups $\pi_1,\pi_2$ and topological groups | [Chapter 8: homotopy groups](#prep-homotopy) |
| Chain complexes, projective and injective modules | [Chapter 10](#chapter-10) |
| Baer's criterion, enough injectives, dimension shifting | [Chapter 10: injectives](#prep-injective) |
| Heine–Borel, tube lemma, Lebesgue numbers, compact images and closed subsets | [Chapter 12B](#prep-compact) |
| Compact-to-Hausdorff bijections are homeomorphisms | [Chapter 12E](#prep-urysohn) (part (c)) |
| Prime ideals, local rings, Spec, the sheaf property on basic opens | [Chapter 12D](#prep-structure-sheaf) |
| Filters, the ultrafilter lemma | [Chapter 12E](#prep-ultrafilter) |
| Tychonoff's theorem | [Chapter 12E](#prep-tychonoff) |
| Normality, Urysohn's lemma, embedding in a cube | [Chapter 12E](#prep-urysohn) |
| Lattices, Boolean algebras, atoms | [Chapter 12G](#prep-boolean) |
| Characters of finite abelian groups, roots of unity | [Chapter 12G](#prep-characters) |
| Structure theorem for finite abelian groups | [Chapter 12G](#prep-structure) |
| Covering maps, path and homotopy lifting | [Chapter 12H](#prep-coverings) |
| Bump functions, inverse function theorem, regular values | [Chapter 12I](#prep-bump), [IFT](#prep-ift) |
| Smooth manifolds, maximal atlases, Hadamard's lemma | [Chapter 12I](#prep-manifolds), [Hadamard](#prep-hadamard) |
| Partitions of unity, embedding compact manifolds | [Chapter 12I](#prep-partitions), [embedding](#prep-whitney) |
| Vector bundles, differential forms, Poincaré lemma | [Chapter 12I](#prep-vector-bundles), [forms](#prep-forms), [Poincaré](#prep-poincare) |
| Van Kampen with several base points | [Chapter 12H](#prep-vk-basepoints) |
| Semilocal simple connectivity, the universal cover | [Chapter 12H](#prep-universal-cover) |

## How to use this book

The proofs are the problems. Definitions and conventions are supplied in the text. Write down the maps and their types before manipulating their composites. Every universal property should be proved in both directions: construct the promised map and prove its uniqueness. In a Two proofs problem, write both proofs fully before reading the comparison part. Many of the insights come from noticing which step of the traditional proof the categorical proof replaces.

**Starting background.** Proof-writing, sets and functions, and elementary linear algebra. The opening toolkit covers quotient proofs; prerequisite problems introduce the algebra, topology, field theory, and analysis when they are first used. Advanced capstones list their prerequisites; every result used without proof is labeled **Theorem (cited)**.

**Conventions.** $gf$ means $g\circ f$. Categories are locally small; limits and colimits refer to small diagrams unless otherwise specified. For functor categories take a small source, or work in an enlarged universe if the source is large. Rings have units and ring maps preserve them. In problems about commutative rings, include the zero ring. Modules are left modules unless a right action is specified. Full subcategories inherit all maps between their objects.

## Reading routes

**To see category theory being proved:** follow the **Core proof path** at the start of each chapter. The first pass through Chapters 1–5 builds the basic language and its universal constructions; continue to Chapters 7 and 11 for monads and Kan extensions. Take Chapters 6 and 10 for exactness and derived functors, Chapter 8 for monoidal structure, or Chapter 9 for filtered colimits and coends. In particular, 11.5 needs Chapter 9, and 11.8 uses the Chapter 9 exit; the rest of Chapter 11 does not need Chapter 9.

For a first course, work through Chapters 1–6, then choose a continuation.

- **Categorical spine:** 1–5, 7, and 11. Chapter 9 supplies an optional second proof of the left Kan extension formula.
- **Two proofs route:** 3.6, 3.10, 4.7, 4.9, 5.7, 5.8, 6.3, 6.4, 6.7, 8.7, 9.7, 10.9, 12.15, 12.20, 12.23, 12.28, and 12.31 (the last two need the 12I prerequisite problems). This route samples the whole book; read the definitions just before each problem.
- **Representation theory:** 1–6, then 8, 10, 11, and 12A. The running examples are $C_2$, permutation representations, and induction along subgroup inclusions.
- **Algebra and exactness:** after Chapters 1–2, take 3–6, 8–10, and 12D. Follow tensor from its construction through adjunction, exactness, and affine geometry.
- **Galois theory and duality:** 1–5, 7, then 12G, 12B, and 12H (12H needs 12B, which needs only 2.8, 4.1–4.3, and the metric-space prerequisite). Follow Galois connections from powersets to fields to covering spaces.
- **Smooth manifolds:** 1–6, Chapter 9 through 9.4, 10.1, the dimension-shifting prerequisite before 10.8, the [compactness prerequisite](#prep-compact) of 12B, part (c) of the [Urysohn prerequisite](#prep-urysohn) of 12E, 12C, then 12I. Assumes only undergraduate calculus and linear algebra; the manifold foundations follow Warner.
- **Topology and local data:** 1–5, 7, 9, and 12B–F (read 10.1 before 12F). Follow dense inclusions, gluing, germs, and ultrafilters.
- **Algebraic topology:** 1–5 (with 2.8, 2.9, 4.2 and 5.1(d); for 4.2(e) read the [compactness prerequisite](#prep-compact)(a)–(c) and part (c) of the [Urysohn prerequisite](#prep-urysohn) first), 8.7–8.9, the Chapter 9 exit, 10.1–10.3 and 10.8 (with the dimension-shifting prerequisite before it), 11.1, 11.2 and 11.6–11.8, then 12B, 12F, and 12H. Continue in the companion *Topology Through Problems, Volume II*.
- **Order, logic, and combinatorics:** 1–5, 7–9, and 11. Follow preorders, the diagonal argument, free paths, quivers, and adjoints expressed as inequalities.

## Contents

[Opening toolkit: composition and well-definedness](#chapter-0)

1. [Categories, actions, and what maps remember](#chapter-1)
2. [Functors, natural transformations, and equivalence](#chapter-2)
3. [Representability, universal problems, and Yoneda](#chapter-3)
4. [Limits and colimits](#chapter-4)
5. [Adjunctions, tensor–Hom, induction, and Galois theory](#chapter-5)
6. [Exactness, splitting, and Maschke's theorem](#chapter-6)
7. [Monads and their algebras](#chapter-7)
8. [Monoidal and closed categories](#chapter-8)
9. [Filtered colimits, finality, ends, and coends](#chapter-9)
10. [Resolutions, Tor, Ext, and group cohomology](#chapter-10)
11. [Kan extensions](#chapter-11)
12. [Capstones](#chapter-12)
13. [Cited theorems](#cited-theorems)
14. [Pattern atlas](#pattern-atlas)
15. [Notation index](#notation-index)

Hints and condensed solutions: see the companion file.

The scope follows the core themes of Tom Leinster's *Basic Category Theory*, the cross-disciplinary approach and Kan extension arc of Emily Riehl's *Category Theory in Context*, and the broader reach of Saunders Mac Lane's *Categories for the Working Mathematician*. Problem formulations in this book are original.



<a id="chapter-0"></a>

# Opening toolkit. Composition and well-definedness

**Starting point.** This book assumes elementary proofs, sets and functions, and basic linear algebra. Read $gf$ as “first $f$, then $g$”; check that the codomain of $f$ is the domain of $g$. To check a proposed formula on equivalence classes, start with two representatives of the same class and prove their outputs agree. To prove uniqueness, work out what any possible answer must do before constructing one. This book uses ordinary set theory with choice, in the form of **Zorn's lemma**: if every chain in a nonempty partially ordered set has an upper bound, there is a maximal element. Small diagrams have sets of objects and arrows.

**Definitions.** For a set map $f:X\to Y$, the fiber over $y$ is $f^{-1}(\{y\})$. A relation $\sim$ is an equivalence relation if it is reflexive, symmetric, and transitive. The quotient $X/{\sim}$ is the set of classes.

<a id="toolkit-factor"></a>

**Toolkit problem T1 [Factor a map through its information loss] ★**

- **(a)** Prove that the fibers of a function $f$ are the classes of the relation $x\sim x'$ iff $f(x)=f(x')$.
- **(b)** Prove that a map $g:X\to Z$ descends uniquely to $X/{\sim}$ iff it is constant on classes.
- **(c)** Use (b) to factor $f$ as a surjection followed by an injection into $Y$.
- **(d)** To distinguish *existence* from *uniqueness*, give a map $g$ constant on fibers whose induced map $f(X)\to Z$ has more than one extension to a map $Y\to Z$.

This is the method for coequalizers, tensor generators and relations, and stalks.

<a id="toolkit-relations"></a>

**Toolkit problem T2 [A generated relation need not be the given relation] ★★**

- **(a)** On a set, specify pairs of elements to identify. Characterize the least equivalence relation containing the pairs by finite zigzags.
- **(b)** Prove any function identifying the chosen pairs is constant on zigzags.
- **(c)** Give a three-element example in which reversing arrows alone is not enough to make the relation transitive.
- **(d)** Compare this construction with reachability by directed paths: which step must you omit to obtain a preorder instead?

This supplies the two different constructions used for free paths and set colimits.

<a id="chapter-1"></a>

# Chapter 1. Categories, actions, and what maps remember

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[1.1](#problem-1-1), [1.3](#problem-1-3), [1.4](#problem-1-4), [1.5](#problem-1-5)**: Build the basic categories: ordinary structure, order, one-object multiplication, and freely generated paths. The path construction is used in 2.1.
- **[1.6](#problem-1-6), [1.10](#problem-1-10)**: Prove uniqueness of inverses and build the opposite category so proofs can be dualized.
- **[1.11](#problem-1-11), [1.12](#problem-1-12), [1.13](#problem-1-13), [1.14](#problem-1-14)**: Derive cancellation and splitting implications. Use concrete test maps and counterexamples to see which converses depend on the category.
- **[1.16](#problem-1-16), [1.17](#problem-1-17), [1.18](#problem-1-18), [1.19](#problem-1-19)**: Prove uniqueness of splittings, distinguish idempotents that split from ones that do not, and test equivariant splitting before Chapter 6.

**First question.** When can we treat a structure-preserving map like an ordinary function, and when does that analogy fail? We will start with familiar maps, build group representations immediately, then use both to decide what the arrows of a category actually remember.

## 1A. Categories from familiar maps, actions, and generators

**Definition 1.1 (Category).** A category $\mathcal C$ consists of objects, a collection $\mathcal C(A,B)$ of morphisms from $A$ to $B$ for each pair, an identity $1_A$ for each object, and composition $\mathcal C(B,C)\times\mathcal C(A,B)\to\mathcal C(A,C)$. The axioms are $(hg)f=h(gf)$ and $1_Bf=f=f1_A$ whenever the expressions are defined. A category is **locally small** if each hom-collection is a set and **small** if, in addition, its objects form a set.

<a id="prep-groups"></a>

**Background: groups and their maps.** A monoid is a set with an associative product and identity; a group is a monoid in which every element is invertible. A homomorphism preserves product and identity. A subgroup $H\le G$ is closed under products and inverses and contains the identity. For the first problem use group homomorphisms and linear maps, respectively, as arrows in $\mathbf{Grp}$ and $\mathbf{Vect}_k$.

<a id="problem-1-1"></a>

**Problem 1.1 [Core: familiar categories] ★**

- **(a)** In each of $\mathbf{Set}$, $\mathbf{Grp}$, and $\mathbf{Vect}_k$, specify objects, arrows, and composition.
- **(b)** Explain why the category axioms hold, distinguishing the axiom of associativity from closure under composition.
- **(c)** For a set of cardinality two, determine how many endomorphisms it has in Set and how many of them have two-sided inverses.

**Definition 1.2 (Actions and intertwiners).** A left action of a group $G$ on $X$ is an assignment $(g,x)\mapsto gx$ with $1x=x$ and $g(hx)=(gh)x$. A representation over a field $k$ is a $k$-vector space $V$ with a left action by linear automorphisms. An intertwiner $u:V\to W$ is a linear map with $u(gv)=g u(v)$. A subspace is invariant if every $g$ maps it to itself. A map of $G$-sets is equivariant if $f(gx)=gf(x)$. The orbit of $x$ is $\{gx:g\in G\}$ and its stabilizer is the subgroup $\{g:gx=x\}$. An automorphism is an isomorphism from an object to itself.

<a id="problem-1-2"></a>

**Problem 1.2 [Linearization] ★**

- **(a)** For a $G$-set $X$, form the vector space $k[X]$ of finitely supported linear combinations of basis vectors $[x]$. Define $g[x]=[gx]$ and extend linearly. Verify that this is a representation.
- **(b)** Given an equivariant map of sets, construct an intertwiner between the resulting representations and verify that the construction respects identities and composition.

<a id="problem-1-3"></a>

**Problem 1.3 [Core: order as composition] ★**

- **(a)** A preorder is a set with a reflexive, transitive relation $\le$. Make a category with one arrow $x\to y$ if $x\le y$, and none otherwise.
- **(b)** Show conversely that a small category having at most one arrow between any two objects determines a preorder on its objects.
- **(c)** Locate precisely where reflexivity and transitivity enter; explain why antisymmetry is not required.

<a id="problem-1-4"></a>

**Problem 1.4 [Core: one object] ★**

- **(a)** A monoid is a set with an associative binary operation and a two-sided unit. Prove that giving a small one-object category is equivalent to giving a monoid.
- **(b)** For the set of endomorphisms of a vector space, identify the monoid operation and identity.
- **(c)** Explain why using addition and zero instead would produce a different category structure on the same set of arrows.

<a id="problem-1-5"></a>

**Problem 1.5 [Transfer: free paths] ★**

- **(a)** A directed graph consists of vertices and directed edges with specified sources and targets. Define a category with vertices as objects and finite directed paths as arrows, including a path of length zero at each vertex. Verify the axioms.
- **(b)** For the graph with one vertex and two loop edges $a,b$, show that the two paths that traverse $a,b$ in opposite orders are distinct.

Return to this graph in Chapter 2 to prove the universal property of the path category.

**Checkpoint.** The construction $X\mapsto k[X]$ did more than assign a vector space: it also assigned a map to each equivariant map and respected composition. Chapter 2 names those requirements. For now, distinguish the action of an element on a single $X$ from an equivariant map between two different $G$-sets.

## 1B. Isomorphism, orbit data, and duality

**Definition 1.3 (Isomorphism).** An arrow $f:A\to B$ is an isomorphism if an arrow $g:B\to A$ satisfies $gf=1_A$ and $fg=1_B$. If only the first equality is asserted, $g$ is a left inverse; if only the second is asserted, $g$ is a right inverse. A **groupoid** is a category in which every arrow is an isomorphism.

<a id="problem-1-6"></a>

**Problem 1.6 [Core: uniqueness] ★**

- **(a)** If $l$ is a left inverse of $f$ and $r$ a right inverse, prove $l=r$ using only the axioms and the defining equalities. Deduce uniqueness of a two-sided inverse.
- **(b)** Prove that isomorphisms compose and that their inverses compose in the reverse order.

<a id="prep-top"></a>

**Prerequisite problem: continuity is extra structure ★.** A topology on $X$ is a collection of subsets, called opens, containing $\varnothing,X$ and closed under arbitrary unions and finite intersections. A map is continuous if inverse images of opens are open. A neighborhood of $x$ contains some open containing $x$. The closure of $A$ consists of points each of whose neighborhoods meets $A$; $A$ is dense when its closure is all of $X$. A space is Hausdorff when distinct points have disjoint open neighborhoods. A subspace has opens obtained by intersection with ambient opens. A homeomorphism is a continuous bijection with continuous inverse. In $\mathbf{Top}$ take spaces as objects and continuous functions as arrows. Unless stated otherwise, $\mathbb R^n$ carries its usual topology: the opens are the unions of open balls $\{y:\lvert y-x\rvert<r\}$; subsets of $\mathbb R^n$, such as $\mathbb Q\subset\mathbb R$ or $[0,1]$, carry the subspace topology.

- **(a)** Check that identities and composites are continuous using inverse images.
- **(b)** On a two-element set compare the discrete topology (all subsets open) with the indiscrete topology (only $\varnothing,X$ open). Determine which direction the identity is continuous.

<a id="problem-1-7"></a>

**Problem 1.7 [Transfer: same objects, different arrows] ★★**

- **(a)** Determine what an isomorphism means in a preorder category and in a one-object category. Show that a preorder is a poset precisely when its isomorphic objects are equal.
- **(b)** Use the [two topologies just constructed](#prep-top) to show that changing only the arrows changes which pairs of objects are isomorphic: prove that the discrete and indiscrete spaces on two points are not isomorphic in Top although they become isomorphic in Set.

<a id="problem-1-8"></a>

**Problem 1.8 [Transfer: a group action as a groupoid] ★★**

- **(a)** For a left action of a group $G$ on $X$, form a category whose arrows $x\to y$ are the elements $g$ with $gx=y$. Define composition and verify that the category is a groupoid.
- **(b)** Prove that isomorphism classes recover orbits and the automorphism group of $x$ recovers its stabilizer.
- **(c)** Compare the action of the trivial group on a singleton with that of a nontrivial group on a singleton: what information is lost by keeping only the orbit set?

<a id="prep-cosets"></a>

**Prerequisite problem: cosets measure transitivity ★.** The left coset $gH$ is $\{gh:h\in H\}$.

- **(a)** Show that $gH=g' H$ iff $g^{-1}g'\in H$, and that any two cosets meeting at one element are equal.
- **(b)** Conclude that after choosing one representative $r$ per left coset, every $g$ has a unique expression $rh$ with $h\in H$.

In the next problem take $H$ to be a stabilizer. No multiplication of cosets is needed here.

<a id="problem-1-9"></a>

**Problem 1.9 [Three ways to keep action data] ★★**

- **(a)** For a transitive $G$-set $X$ with chosen $x$, identify $X$ with the left cosets of its stabilizer via $gG_x\mapsto gx$.
- **(b)** Compare the orbit set, the groupoid from Problem 1.8, and $k[X]$. For $C_2$ acting transitively on two points, identify what is visible in each description.

**Definition 1.4 (Opposite).** The opposite category $\mathcal C^{\mathrm{op}}$ has the same objects, with arrows $f^{\mathrm{op}}:B\to A$ for each $f:A\to B$ in $\mathcal C$. Composition is given by $g^{\mathrm{op}} f^{\mathrm{op}}=(fg)^{\mathrm{op}}$ whenever defined, and identities are inherited.

<a id="problem-1-10"></a>

**Problem 1.10 [Core: duality] ★**

- **(a)** Verify the axioms for $\mathcal C^{\mathrm{op}}$.
- **(b)** Identify the opposite of a preorder category and of a monoid category in their original mathematical languages.
- **(c)** Rewrite “$f$ has a left inverse” inside the opposite category.
- **(d)** Distinguish between reversing every arrow and taking its inverse: which construction is available even when arrows are not invertible?

## 1C. Cancellation depends on the available test maps

**Definition 1.5 (Monomorphism and epimorphism).** An arrow $f:A\to B$ is **monic** if $fu=fv$ implies $u=v$ for each pair $u,v:X\to A$. It is **epic** if $uf=vf$ implies $u=v$ for each pair $u,v:B\to Y$. A **split monomorphism** has a left inverse; a **split epimorphism** has a right inverse. A category is **balanced** if every arrow that is both monic and epic is an isomorphism.

<a id="problem-1-11"></a>

**Problem 1.11 [Core: the implication diagram] ★**

- **(a)** Prove that a split monomorphism is monic; obtain the dual by passing to the opposite category.
- **(b)** Prove that isomorphisms are both split monomorphisms and split epimorphisms.
- **(c)** If a monic arrow is a split epimorphism, show that it is an isomorphism. State and prove the dual.
- **(d)** Prove that monic arrows compose and deduce the corresponding result for epic arrows.

<a id="problem-1-12"></a>

**Problem 1.12 [Core: test objects] ★★**

- **(a)** Prove that in Set the monomorphisms are the injections and the epimorphisms the surjections. For the converses, find test arrows from a singleton or into a two-element set, respectively.
- **(b)** Prove that in $\mathbf{Vect}_k$ the monomorphisms and epimorphisms are likewise the injective and surjective maps, but now test a kernel vector by a map out of $k$ and a proper image by a quotient map.
- **(c)** Deduce that both categories are balanced.

<a id="problem-1-13"></a>

**Problem 1.13 [Transfer: topology changes the answer] ★★**

- **(a)** Prove that in Top, monic means injective and epic means surjective. For non-surjectivity, try the indiscrete two-point space as a codomain for the two test maps.
- **(b)** Revisit the continuous bijection from Problem 1.7 to show that Top is not balanced.
- **(c)** Switch to the category of Hausdorff spaces. Prove that if $i:A\to X$ is the inclusion of a dense subspace, then $i$ is epic: show that two continuous maps from $X$ to a Hausdorff space that agree on $A$ agree everywhere. Apply this to $\mathbb Q\hookrightarrow\mathbb R$.
- **(d)** Explain why (c) does not contradict (a).

<a id="prep-localization"></a>

**Prerequisite problem: why inverting elements determines maps ★★.** A ring has an abelian additive group and a distributive monoid multiplication. A commutative ring has commutative multiplication; ring homomorphisms preserve both operations and the multiplicative identity. A unit is an element invertible under multiplication. For a commutative ring $R$ and a multiplicatively closed subset $T$ containing $1$, define fractions by $(r,t)\sim(r',t')$ iff $u(t'r-tr')=0$ for some $u\in T$.

- **(a)** Prove transitivity (multiply the two equalities by suitable denominators).
- **(b)** Define addition and multiplication by common-denominator formulas, and check independence of representatives.
- **(c)** Show every map $f:R\to S$ sending $T$ to units extends uniquely by $r/t\mapsto f(r)f(t)^{-1}$.
- **(d)** Test the factor $u$ with $R=\mathbb Z/6$, $T=\{1,3\}$: why must $2/1=0/1$ even though their cross products are unequal?
- **(e)** Specialize to $\mathbb Z\to\mathbb Q$.

<a id="problem-1-14"></a>

**Problem 1.14 [Transfer: epimorphisms in algebra] ★★**

Work in commutative unital rings with unital homomorphisms.

- **(a)** Show that $\mathbb Z\to\mathbb Q$ is monic and epic but not an isomorphism. The epic proof should explain how any map out of $\mathbb Q$ is determined by how it treats integers, using preservation of inverses for units.
- **(b)** Generalize the proof of epicness to $R\to T^{-1}R$, using the fraction description just proved.

<a id="problem-1-15"></a>

**Problem 1.15 [Application: one ranking of arrows fails] ★**

- **(a)** In a preorder category every arrow is monic and epic. Prove that the category is balanced if and only if the preorder is symmetric (an equivalence relation). Deduce that a poset category is balanced iff the poset is discrete.
- **(b)** Compare this failure of balance with Problems 1.13 and 1.14. In each case, give a precise answer to: what arrows would you have needed to distinguish the maps that the existing arrows cannot distinguish, or what inverse does the category lack?

## 1D. When a piece splits off

A vector-space complement does not automatically respect an action. The next sequence develops a way to test for a complement without guessing one: look for a projection in the category that remembers the structure.

**Definition 1.6 (Idempotent and splitting).** An endomorphism $e:A\to A$ is idempotent if $e^2=e$. A splitting consists of $i:B\to A$ and $p:A\to B$ such that $pi=1_B$ and $ip=e$.

<a id="problem-1-16"></a>

**Problem 1.16 [Core: splittings and retracts] ★★**

- **(a)** Show that any pair with $pi=1_B$ gives an idempotent $ip$ on $A$.
- **(b)** If $(i,p)$ and $(i',p')$ split the same $e$, construct mutually inverse arrows between their intermediate objects.
- **(c)** Show that the isomorphism in (b) is unique subject to commuting with the two inclusion maps into $A$.

<a id="problem-1-17"></a>

**Problem 1.17 [Application: projections across fields] ★★**

- **(a)** Split every idempotent in Set, in vector spaces, and in Top using the image with its inherited structure. In Top, prove continuity of the corestriction into the image with its subspace topology.
- **(b)** In vector spaces, show in addition that $v=e(v)+(v-e(v))$ yields $V=\operatorname{im}(e)\oplus\ker(e)$.
- **(c)** In the one-object category of the two-element monoid $\{0,1\}$ under multiplication, prove that $0$ is idempotent and cannot split. Explain why the existence of a splitting depends on more than the equation $e^2=e$.

<a id="prep-characteristic"></a>

**Background: the field can change the answer.** The characteristic of a field is the least positive $n$ such that $n1=0$, or zero if there is no such $n$. Write $C_n$ for a cyclic group of order $n$. Here $C_2$ is generated by a swap whose square is the identity.

<a id="problem-1-18"></a>

**Problem 1.18 [First modular example] ★**

Let the nonidentity element $s$ of $C_2$ swap $e_1,e_2$ in $k^2$.

- **(a)** Identify its fixed vectors.
- **(b)** If $2\ne 0$ in $k$, find invariant lines whose direct sum is $k^2$.
- **(c)** If $2=0$, prove there is only one invariant line by determining all possible eigenvalues.
- **(d)** The underlying action is unchanged; say exactly where the field enters the proof.

Keep this example for Problems 6.5 and 10.7.

<a id="problem-1-19"></a>

**Problem 1.19 [Core: split versus unsplit] ★★**

- **(a)** In abelian groups prove that $\mathbb Z\xrightarrow{\,2\,}\mathbb Z$ is monic but has no left inverse, and that $\mathbb Z\to\mathbb Z/2\mathbb Z$ is epic but has no right inverse.
- **(b)** Contrast this with vector spaces by proving that every mono and epi there splits. Identify the extra choice used in the proof.
- **(c)** An arbitrary complement is adequate for vector spaces; explain why it fails for the characteristic-two representation just above.

**Checkpoint: connect the criteria.** If $V=W\oplus U$ with both summands invariant, show projection onto $W$ along $U$ commutes with the action. Conversely, if $e$ is an equivariant idempotent, show both $\operatorname{im}e$ and $\ker e$ are invariant. Apply the criterion to the fixed line of the swap in characteristic $2$. Chapter 6 supplies a way to turn ordinary projections into equivariant ones when the group order is invertible.

### Exit problem

The category of groups has a trivial group $1$. Prove there is exactly one homomorphism $1\to G$ and exactly one $G\to1$. Compare with the empty set and a singleton in Set. What changes when you ask for a unique arrow *into* an object instead of *out of* it? In the next chapter, functors will give us a way to ask which constructions preserve such behaviors. Chapter 3 will turn the uniqueness condition itself into a general method.


<a id="chapter-2"></a>

# Chapter 2. Functors, natural transformations, and equivalence

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[2.1](#problem-2-1), [2.2](#problem-2-2)**: Prove the free path universal property and read a map of diagrams as a naturality equation. This prepares pointwise limits.
- **[2.3](#problem-2-3), [2.4](#problem-2-4)**: Identify actions and intertwiners as functors and transformations; check variance using duals. These calculations prepare the two hom-functors in Chapter 3.
- **[2.5](#problem-2-5), [2.6](#problem-2-6)**: Construct the category of functors and prove the full-faithfulness and essential-surjectivity criterion. This is used for comparison functors in Chapter 7.

**Goal.** Make the structure of an action, a diagram, and a construction explicit without choosing coordinates.

**Definitions.** A functor $F:\mathcal C\to\mathcal D$ assigns objects and arrows, preserving domains, codomains, identities, and composites. A contravariant functor on $\mathcal C$ is a functor on $\mathcal C^{op}$. A natural transformation $\alpha:F\Rightarrow G$ has components $\alpha_X:FX\to GX$ with $G(f)\alpha_X=\alpha_YF(f)$ for each $f:X\to Y$. A functor is full or faithful if its map on each hom-set is surjective or injective, respectively; it is essentially surjective if every target object is isomorphic to one in its image. An equivalence is a functor admitting a functor in the reverse direction whose two composites are naturally isomorphic to the identities.

**Worked example: one commuting square.** A diagram consisting of a single arrow $a\to b$ in vector spaces gives one map $u:V_a\to V_b$. To compare it with $v:W_a\to W_b$, a pair $p:V_a\to W_a$, $q:V_b\to W_b$ is natural exactly when $v p=q u$, because both routes start at $V_a$ and end at $W_b$. For $u=1_k$ and $v=0:k\to k$ this forces $q=0$ but leaves $p$ arbitrary. This calculation distinguishes the data of the components from the equation that makes them a map of diagrams.

<a id="problem-2-1"></a>

**Problem 2.1 [Core: functors on generators] ★★**

- **(a)** Prove that an assignment of objects to vertices and arrows to edges of a directed graph extends uniquely to a functor out of the path category of Problem 1.5.
- **(b)** Construct the quotient of the path category by a set of relations, using the smallest equivalence relation on parallel paths stable under composition on both sides.
- **(c)** Show that the functor of (a) descends to this quotient precisely when it sends each specified pair to equal arrows.

<a id="problem-2-2"></a>

**Problem 2.2 [Transfer: quivers] ★★**

A quiver is a directed graph; a representation is a functor from its path category to $\mathbf{Vect}_k$.

- **(a)** Describe representations and natural transformations for $1\to2$.
- **(b)** For the quiver $1\to2\to3$ with an additional arrow $1\to3$, impose equality of the long edge and the two-edge path. Compare its representation category before and after imposing this relation.
- **(c)** Is the inclusion of the second category into the first full, faithful, or essentially surjective?

<a id="prep-modules"></a>

**Prerequisite problem: module actions and quotients ★★.** An ideal in a commutative ring is an additive subgroup closed under multiplication by ring elements. In a left module over a ring $R$, vectors form an abelian group, and $r(m+n)=rm+rn$, $(r+s)m=rm+sm$, $(rs)m=r(sm)$, and $1m=m$. A submodule is an additive subgroup closed under scalars. Module maps preserve addition and scalars. A right module instead has $(mr)s=m(rs)$.

- **(a)** Show that abelian groups are exactly $\mathbb Z$-modules and vector spaces are modules over a field.
- **(b)** For a submodule $K\subset M$, define the operations on the cosets $M/K$ and prove they descend.
- **(c)** For $u:M\to N$ prove $M/\ker u\cong\operatorname{im}u$ by constructing the map on cosets and checking injectivity and surjectivity separately.
- **(d)** For an ideal $I\subset R$ prove any module map $R/I\to M$ is uniquely determined by a vector killed by $I$, and any such vector works. Specialize to $\mathbb Z/2\to \mathbb Z$ and $\mathbb Z/2\to\mathbb Z/2$.

These answers will distinguish Hom from tensor in Chapter 6.

<a id="problem-2-3"></a>

**Problem 2.3 [Core: group actions as functors and modules] ★★**

Write $BG$ for the one-object category with arrow group $G$.

- **(a)** Identify $\operatorname{Fun}(BG,\mathbf{Set})$ with $G$-sets and $\operatorname{Fun}(BG,\mathbf{Vect}_k)$ with representations. Check naturality against each $g$.
- **(b)** Define the group algebra $k[G]$ as finite sums of elements of $G$ with multiplication extended bilinearly. Extend an action to a left $k[G]$-module action and recover it by restriction to basis group elements.
- **(c)** Check the two constructions of (b) on objects and maps.

<a id="problem-2-4"></a>

**Problem 2.4 [Core: variance and naturality] ★★**

- **(a)** Show that $V^*=\operatorname{Hom}_k(V,k)$ and $f^*(\lambda)=\lambda f$ define a contravariant functor.
- **(b)** Prove $\eta_V(v)(\lambda)=\lambda(v)$ defines a natural map $V\to V^{**}$, and that it is invertible for finite-dimensional $V$.
- **(c)** *(Optional, infinite dimension.)* For $V$ with an infinite basis indexed by $I$, choose a nonzero functional on $k^I/k^{(I)}$, pull it back to an element of $V^{**}$ via the quotient, and show it is not evaluation at a vector.
- **(d)** Why is the assignment $V\to V^*$ not a natural transformation from the identity to dualization as stated?
- **(e)** For a finite-dimensional representation define $(g\lambda)(v)=\lambda(g^{-1}v)$ and prove evaluation to the double dual is equivariant.

<a id="problem-2-5"></a>

**Problem 2.5 [Core: functor categories] ★**

- **(a)** Define composition of natural transformations componentwise and prove it is natural.
- **(b)** Show that componentwise inverses of an invertible family of natural components are natural.
- **(c)** For $S:\mathcal B\to\mathcal C$ and $T:\mathcal D\to\mathcal A$, define post- and precomposition on $\operatorname{Fun}(\mathcal A,\mathcal B)$. Check that they commute.

**Bridge: choose only objects; force the arrows.** For an essentially surjective, fully faithful $F$, fix isomorphisms $i_D:FC_D\to D$. As a separate check, find the unique $u:C_D\to C_E$ that could make $i_E F(u)=v i_D$ for a given $v:D\to E$. Rewrite the equation as a condition on $F(u)$. In the next proof, that equation determines $G(v)$, and faithfulness proves the composition law without a further choice.

<a id="problem-2-6"></a>

**Problem 2.6 [Core: equivalence criterion] ★★★**

- **(a)** Prove that an equivalence is fully faithful and essentially surjective.
- **(b)** Conversely, choose for each $D$ an object $C_D$ and isomorphism $FC_D\to D$. Transport an arrow across these isomorphisms and lift it by full faithfulness to define $G$. Check composition.
- **(c)** Construct both natural isomorphisms $FG\cong1$ and $GF\cong1$.

<a id="problem-2-7"></a>

**Problem 2.7 [Transfer: matrices] ★★**

- **(a)** Form the category whose objects are nonnegative integers and whose arrows $n\to m$ are $m\times n$ matrices over $k$. Prove the functor to finite-dimensional vector spaces given by standard column spaces is an equivalence.
- **(b)** Explain why choosing a basis in each space is not the same as asserting that every linear map preserves preferred bases.

<a id="prep-pasting"></a>

**Background: products with an interval, disks, and gluing.** The next two problems use three facts about spaces. First, $D^n=\{x\in\mathbb R^n:\lvert x\rvert\le1\}$ is the closed unit disk and $S^{n-1}=\{x:\lvert x\rvert=1\}$ its boundary sphere, both with the subspace topology (the [continuity prerequisite](#prep-top)). Second, $X\times Y$ has as opens the unions of products $U\times V$ of opens, and a map $Z\to X\times Y$ is continuous iff both coordinates are; Problem 4.2(c) and the [product prerequisite](#prep-product) before 4.8 treat this systematically. In particular, if $k:X\to X'$ is continuous then so is $k\times1_{[0,1]}:X\times[0,1]\to X'\times[0,1]$. Third, the **pasting lemma**: if $X=A\cup B$ with $A,B$ closed, a function on $X$ whose restrictions to $A$ and to $B$ are continuous is continuous. (Check it: the inverse image of a closed set is the union of two sets closed in $A$ and $B$, hence closed in $X$.) Concatenating paths, and stacking two homotopies, are applications of the pasting lemma.

<a id="problem-2-8"></a>

**Problem 2.8 [Transfer: paths and homotopy] ★★★**

Two paths $[0,1]\to X$ with the same endpoints are homotopic relative to the endpoints if connected by a continuous family holding endpoints fixed. If $\alpha$ is a path from $x$ to $y$ and $\beta$ a path from $y$ to $z$, write $\beta\alpha$ for the path that runs through $\alpha$ first and then $\beta$, each at double speed, and $[\beta][\alpha]$ for its class. This matches the convention $gf$ = "first $f$, then $g$".

- **(a)** Define the fundamental groupoid $\Pi_1(X)$ using path classes, and show concatenation is well defined on classes.
- **(b)** Prove that composing a path with a continuous nondecreasing $\phi:[0,1]\to[0,1]$ fixing $0,1$ does not change its class, by interpolating between $\phi$ and the identity. Deduce associativity, and the unit laws for constant paths (use a $\phi$ that is constant on half of the interval).
- **(c)** Show that reversal gives inverses and that continuous maps induce functors.

<a id="problem-2-9"></a>

**Problem 2.9 [Transfer: the homotopy category and $\pi_0$] ★★**

Two continuous maps $f,g:X\to Y$ are homotopic, $f\simeq g$, if some continuous $H:X\times[0,1]\to Y$ has $H(-,0)=f$ and $H(-,1)=g$. A path component of $X$ is a class of points joined by paths.

- **(a)** Show that $\simeq$ is an equivalence relation on each hom-set of $\mathbf{Top}$ and is stable under composition on both sides (use the [pasting lemma](#prep-pasting) for transitivity). As in 2.1(b), a congruence on any category (an equivalence relation on each hom-set, stable under composition on both sides) gives a quotient category with the same objects and classes of arrows as arrows. Form this quotient $h\mathbf{Top}$, the **homotopy category**.
- **(b)** Show that the set $\pi_0(X)$ of path components is a functor $\mathbf{Top}\to\mathbf{Set}$ that factors through $h\mathbf{Top}$ (compare 2.1(c)). Deduce that a homotopy equivalence (an isomorphism in $h\mathbf{Top}$) induces a bijection on path components.
- **(c)** Show that $\mathbb R^n$ and $D^n$ are isomorphic to a point in $h\mathbf{Top}$, but $\mathbb R^n$ is not isomorphic to a point in $\mathbf{Top}$ for $n\ge1$, and that the inclusion $S^{n-1}\hookrightarrow\mathbb R^n\setminus\{0\}$ is an isomorphism in $h\mathbf{Top}$.
- **(d)** Let $H$ be a homotopy from $f$ to $g$. Show that the classes of the paths $t\mapsto H(x,t)$ are the components of a natural isomorphism $\Pi_1(f)\cong\Pi_1(g)$ of functors $\Pi_1(X)\to\Pi_1(Y)$. For naturality, restrict $H$ to $\gamma\times[0,1]$ for a path $\gamma$ and read the square $[0,1]^2$ along its two boundary routes.
- **(e)** Explain why (d) does *not* make $\Pi_1$ a functor on $h\mathbf{Top}$ with values in groupoids and functors, and what it does make it. (Use 2.5(c) to check that composition is well defined on natural-isomorphism classes of functors.)

**Exit.** Invertibility of an intertwiner, a natural transformation, and a matrix arrow are now visibly instances of one definition. Find an example where an equivalence of categories is not an isomorphism of categories.

<a id="chapter-3"></a>

# Chapter 3. Representability, universal problems, and Yoneda

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[3.1](#problem-3-1), [3.2](#problem-3-2)**: Find universal elements, prove their uniqueness, and express them as initial or terminal objects of categories of elements.
- **[3.3](#problem-3-3), [3.4](#problem-3-4)**: Construct one representing object from generators and relations; use its universal property to compute and define its action on maps. This is the tensor needed in Chapter 5.
- **[3.5](#problem-3-5), [3.7](#problem-3-7)**: Prove Yoneda, derive full faithfulness, and turn natural isomorphisms into canonical isomorphisms of objects. Use this in 4.10 and 5.2.
- **Two proofs:** [3.6](#problem-3-6) (Cayley) and [3.10](#problem-3-10) (Cantor) are short and show what Yoneda-style arguments replace.

**Definitions.** Write $\mathcal C(A,-)$ and $\mathcal C(-,A)$ for the covariant and contravariant hom-functors. A covariant set-valued functor $F$ is represented by $(A,a)$ if $a\in F(A)$ and $f\mapsto F(f)(a)$ is a bijection $\mathcal C(A,X)\to F(X)$ for every $X$. The dual definition uses arrows $X\to A$. A presheaf on $\mathcal C$ is a functor $\mathcal C^{op}\to\mathbf{Set}$. For $S:\mathcal A\to\mathcal C$ and $T:\mathcal B\to\mathcal C$, an object of $(S\downarrow T)$ is $(a,b,u:Sa\to Tb)$; a map $(a,b,u)\to(a',b',u')$ is a pair $(f,g)$ with $Tg\,u=u'\,Sf$. An initial object has exactly one arrow to every object; a terminal object is initial in the opposite category. Write $!:X\to1$ for the unique arrow to a terminal object $1$. A **product** of $A$ and $B$ is an object $A\times B$ with projections to $A$ and $B$ such that each pair $f:X\to A$, $g:X\to B$ corresponds to a unique $\langle f,g\rangle:X\to A\times B$ whose composites with the projections are $f$ and $g$. (Chapter 4 treats products systematically; 3.10(b) needs only this definition.)

**Worked example: one representing object.** The underlying-set functor on vector spaces is represented by $k$ with universal vector $1$. A vector $v\in V$ gives the unique linear map $k\to V$ sending $a$ to $av$. If $u:V\to W$, postcomposing gives the map sending $1$ to $u(v)$. This last sentence is naturality; it is what makes the bijections, one for each $V$, a single comparison of functors. For the ring example below, $\mathbb Z[t]$ denotes the ring of polynomials in one indeterminate with integer coefficients; evaluation at a chosen ring element defines the unique unital map with that value of $t$.

<a id="problem-3-1"></a>

**Problem 3.1 [Core: universal elements in the wild] ★★**

- **(a)** Exhibit representing objects and universal elements for the underlying set of a group, the idempotents of a commutative ring, and the underlying set of a $G$-representation.
- **(b)** Compare $\operatorname{Hom}_{k[G]}(k[G],V)$ with $\operatorname{Hom}_{k[G]}(k,V)$ for the trivial action on $k$. Identify the element detected by evaluation at $1$ in each case.

<a id="problem-3-2"></a>

**Problem 3.2 [Core: category of elements] ★★**

- **(a)** For covariant $F$, form a category $\operatorname{el}F$, the **category of elements**, with objects $(X,x)$, $x\in FX$, and arrows $f:X\to Y$ satisfying $F(f)x=y$. Prove that a representing pair is exactly an initial object.
- **(b)** Prove uniqueness of representing pairs up to a unique isomorphism carrying the universal element.
- **(c)** For a presheaf $P$ construct its category of elements $\operatorname{el}P$ with arrows $f:X\to Y$ satisfying $x=P(f)y$, and show that a representing pair is terminal.
- **(d)** Identify the first construction as the comma category $(1\downarrow F)$, where $1$ is the functor from the terminal category picking out a singleton, and the second as $(1\downarrow P)^{op}$. Check that the opposite is needed: in $(1\downarrow P)$ the arrows go the other way. (Compare 11.6(a), where $(y\downarrow P)$ gives $\operatorname{el}P$ without an opposite.)

<a id="prep-free"></a>

**Prerequisite problem: extend on generators, then impose relations ★.** Let $R^{(S)}$ be the finitely supported functions $S\to R$, with basis elements $[s]$ taking value $1$ at $s$ and zero elsewhere.

- **(a)** Prove each function $S\to M$ extends uniquely to an $R$-linear map $R^{(S)}\to M$.
- **(b)** Show that $R^{(S)}$ and $R^S$ coincide for finite $S$ but differ for infinite $S$ and nonzero $R$.
- **(c)** A presentation with generators and relations means the free module on those generators modulo the submodule spanned by the specified relations. For $R=\mathbb Z$ use the presentation with one generator $x$ and relation $2x=0$ to show that generators plus relations classify maps by *permitted images* of the generators.

This is exactly what is needed to construct the tensor product and a free resolution.

<a id="problem-3-3"></a>

**Problem 3.3 [Core: tensor product exists] ★★**

- **(a)** For modules $M,N$ over commutative $R$, form the free module on pairs $(m,n)$ and quotient by relations for additivity and $R$-linearity in each variable. Prove that the resulting pair $(M\otimes_R N,(m,n)\mapsto m\otimes n)$ represents bilinear maps into a variable module.
- **(b)** Show that pure tensors generate but need not exhaust the module: in $k^2\otimes_k k^2$ exhibit a tensor whose coefficient matrix has rank $2$.

<a id="problem-3-4"></a>

**Problem 3.4 [Transfer: compute from the universal property] ★★**

- **(a)** Show that maps out of $(R/I)\otimes_R N$ correspond naturally to linear maps out of $N$ vanishing on $IN$. Exhibit inverse maps between $(R/I)\otimes_R N$ and $N/IN$.
- **(b)** Construct tensor on pairs of linear maps and verify identities and composition on pure tensors. Explain why this suffices even though not every tensor is pure.

Problem 6.7 gives a second proof of (a) that never constructs an element.

**Bridge: why the identity knows every component.** In the preceding examples every element classified by $A$ is obtained by transporting a universal element. Now let $\alpha:\mathcal C(A,-)\Rightarrow F$ be unknown. The element $f\in\mathcal C(A,X)$ is the transport of $1_A$ along $f:A\to X$. Write the naturality equation on just that element. Which values of $\alpha$ could still be chosen independently? The next problem asks you to turn this observation into a bijection and check its naturality in two variables.

<a id="problem-3-5"></a>

**Problem 3.5 [Core: Yoneda] ★★**

- **(a)** For covariant $F$, prove that evaluation at $1_A$ gives a bijection $\operatorname{Nat}(\mathcal C(A,-),F)\cong F(A)$. Reconstruct the transformation from an element and prove both maps are inverse.
- **(b)** Verify naturality in $A$ and $F$.
- **(c)** Dualize and deduce that $A\mapsto\mathcal C(-,A)$ embeds $\mathcal C$ fully faithfully into its presheaf category. This is the **Yoneda embedding**, written $y$.

<a id="problem-3-6"></a>

**Problem 3.6 [Two proofs: Cayley's theorem] ★★**

Cayley's theorem says every group $G$ is isomorphic to a subgroup of the permutation group $\operatorname{Sym}(G)$.

- **(a) Traditional.** Send $g$ to the permutation $\lambda_g(x)=gx$. Prove $\lambda_g$ is a bijection, $\lambda_{gh}=\lambda_g\lambda_h$, and $\lambda_g=1$ only if $g=1$.
- **(b) Categorical.** View $G$ as $BG$. Identify the representable presheaf $BG(-,*)$ with the set $G$ under *right* multiplication. Use Yoneda to prove that its natural endomorphisms are exactly the left multiplications, and that the Yoneda embedding $BG(*,*)\to\operatorname{Nat}$ is an injective homomorphism into the permutations of $G$.
- **(c) Compare.** Which permutations of $G$ commute with every right multiplication? Repeat (b) for a monoid, deducing that every monoid embeds in a monoid of endofunctions; which step of (a) needs adjusting for monoids? What does (b) say for a one-object category that (a) does not, and for a category with many objects?

<a id="problem-3-7"></a>

**Problem 3.7 [Core: canonical comparisons] ★★**

- **(a)** Given a natural transformation between two representable functors, determine the direction of the corresponding arrow for covariant and contravariant representables.
- **(b)** Prove that natural isomorphisms give isomorphisms of representing objects.
- **(c)** Apply this to prove $R\otimes_R N\cong N$, by showing that both represent bilinear maps $R\times N\to P$, and to construct the symmetry of tensor from swapping inputs in a bilinear map. Prove swapping twice gives the identity without choosing any bases.

<a id="problem-3-8"></a>

**Problem 3.8 [Transfer: local functions] ★★**

- **(a)** On the poset of open subsets of $X$, build presheaves of functions to a fixed set $S$ and of continuous real-valued functions. Describe the category of elements for the second.
- **(b)** Use Yoneda to identify all maps from the representable at $U$ into a presheaf $P$.
- **(c)** Take $P$ to be representable at $V$ and state exactly for which pairs $(U,V)$ a map exists. Compare a category-of-elements arrow to the act of restricting a section.

<a id="prep-polynomial"></a>

**Prerequisite problem: polynomial rings and determinants ★.** Write $\mathbb Z[x_1,\ldots,x_m]$ for polynomials with integer coefficients. In a commutative ring without zero divisors (an integral domain), a nonunit $p\ne0$ is *irreducible* if $p=ab$ forces $a$ or $b$ to be a unit, and *prime* if $p\mid ab$ implies $p\mid a$ or $p\mid b$. A *UFD* is an integral domain in which every nonzero nonunit is a product of irreducibles, uniquely up to order and units; in a UFD, irreducibles are prime. The *fraction field* of an integral domain $B$ is $T^{-1}B$ for $T=B\setminus\{0\}$ ([localization prerequisite](#prep-localization)).

- **(a)** Prove that a ring map $\mathbb Z[x_1,\ldots,x_m]\to A$ to a commutative ring is the same as a choice of $m$ elements of $A$. Prove that for $f$ in a commutative ring $B$, maps $B[1/f]\to A$ are the maps $B\to A$ sending $f$ to a unit.
- **(b)** Recall that $\det:M_n(A)\to A$ is given by a polynomial in the entries with integer coefficients, that $\det(XY)=\det X\det Y$, and that $X$ is invertible iff $\det X$ is a unit of $A$ (use the adjugate matrix). Check each claim for $n=2$.
- **(c)** *(Challenge ★★★: Gauss's lemma.)* Call a polynomial over a UFD *primitive* if its coefficients have no common prime factor. Prove that a product of primitive polynomials is primitive, by reducing modulo a prime $p$ and using that $(B/p)[x]$ has no zero divisors. Deduce that if $B$ is a UFD then so is $B[x]$: factor in $K[x]$ for the fraction field $K$ (where the division algorithm and Bézout show that irreducibles are prime, so $K[x]$ is a UFD) and clear denominators. Conclude $\mathbb Z[x_{ij}]$ is a UFD.
- **(d)** *(Challenge ★★★.)* Prove that $\det$ is irreducible in $\mathbb Z[x_{ij}]$. Each variable occurs in $\det$ with degree exactly one, so in a factorization $\det=fg$ each variable occurs in exactly one factor. Show two entries of the same row, or of the same column, must occur in the same factor: otherwise $fg$ would contain a monomial with two entries from one row. Conclude one factor contains no variable, and that it is $\pm1$ because a coefficient of $\det$ is $\pm1$.
- **(e)** If $p$ is a prime element of a UFD $B$, prove the units of $B[1/p]$ are exactly $up^m$ with $u$ a unit of $B$ and $m\in\mathbb Z$. Deduce that the units of $\mathbb Z[x_{ij}][1/\det]$ are exactly $\pm\det^m$ (by (c) and (d), $\det$ is irreducible, hence prime, in the UFD $\mathbb Z[x_{ij}]$).

<a id="problem-3-9"></a>

**Problem 3.9 [Transfer: functors of points] ★★**

- **(a)** Show that $\operatorname{GL}_n:\mathbf{CRing}\to\mathbf{Set}$ is represented by $\mathbb Z[x_{ij}][1/\det]$ and the unit-group functor $A\mapsto A^\times$ by $\mathbb Z[t,t^{-1}]$. Identify the universal elements.
- **(b)** Use Yoneda to prove that the natural transformations $\operatorname{GL}_n\Rightarrow(-)^\times$ of set-valued functors are exactly $X\mapsto\pm\det(X)^m$.
- **(c)** Which of them are natural *group homomorphisms*? Explain why the trace is not among them, and why the theorem "$\det$ is essentially the only multiplicative polynomial invariant of matrices" is now a calculation of a unit group.

<a id="prep-diagonal"></a>

**Prerequisite problem: the diagonal argument ★.** Write $\mathcal P(A)$ for the power set and $2^A$ for functions $A\to\{0,1\}$.

- **(a)** Construct a bijection $\mathcal P(A)\cong 2^A$ natural in $A$ for inverse images (that is, a natural isomorphism of contravariant functors).
- **(b)** Show that $a\mapsto\{a\}$ is an injection $A\to\mathcal P(A)$.
- **(c)** *(Schröder–Bernstein ★★.)* Given injections $f:X\to Y$ and $g:Y\to X$, prove there is a bijection $X\to Y$. Trace each element backwards through $g^{-1}$ and $f^{-1}$ as far as possible; partition $X$ according to whether the backward chain stops in $X$, stops in $Y$, or never stops, and use $f$ on the first and third parts and $g^{-1}$ on the second. Deduce that $|X|<|Y|$ (an injection but no bijection) is a sensible definition.

<a id="problem-3-10"></a>

**Problem 3.10 [Two proofs: Cantor's theorem and Lawvere's fixed-point theorem] ★★**

Cantor's theorem says no function $A\to\mathcal P(A)$ is surjective.

- **(a) Traditional.** Given $\phi:A\to\mathcal P(A)$, show the set $D=\{a: a\notin\phi(a)\}$ is not in the image.
- **(b) Categorical.** In a category with finite products and terminal object $1$, call $\phi:A\times A\to B$ *weakly point-surjective* if every $g:A\to B$ equals $\phi\circ\langle 1_A, a\circ !\rangle$ for some point $a:1\to A$. Prove Lawvere's theorem: if such $\phi$ exists, every $t:B\to B$ has a fixed point $b:1\to B$, that is, $tb=b$. Deduce Cantor's theorem with $B=\{0,1\}$ and $t$ the negation.
- **(c) Compare.** Identify the set $D$ of (a) inside the proof of (b). Use (b) to explain Russell's paradox and the unsolvability of the halting problem, identifying $\phi$ and $t$ in each. What does (b) say when $t$ *does* have a fixed point, as for a continuous self-map of an interval?

**Exit.** Give two different natural operations on the elements of groups, identify their representing arrows $\mathbb Z\to\mathbb Z$, and check what composition does. Which of the operations are group homomorphisms on every group?

<a id="chapter-4"></a>

# Chapter 4. Limits and colimits

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[4.1](#problem-4-1), [4.3](#problem-4-3), [4.4](#problem-4-4)**: Build basic shapes, construct arbitrary small limits from products and equalizers, and paste pullbacks. Dualize the proofs.
- **[4.5](#problem-4-5)**: Prove pointwise computation of limits and colimits in functor categories. Use this for quivers, presheaves, and density.
- **[4.9](#problem-4-9), [4.10](#problem-4-10)**: Separate preservation, reflection, and creation. Then prove that a limit represents cones and that universal choices give adjoints to the diagonal. The latter is the prototype for 11.1.
- **Two proofs:** [4.7](#problem-4-7) proves the Chinese remainder theorem as a pullback; [4.9](#problem-4-9) constructs limits of groups twice.

**Definitions.** A cone on $D:J\to\mathcal C$ with vertex $X$ is a family $X\to Dj$ compatible with each arrow of $J$. A limit is a terminal cone. A cocone reverses the cone maps; a colimit is an initial cocone. A product is the limit of a discrete diagram; a pullback is the limit of a cospan; an equalizer is the limit of a parallel pair, described by its leg to the common source. Coproducts, pushouts, and coequalizers are dual.

**Worked example: a constraint represented by an object.** To give a map $X\to A\times B$ is to give two maps with domain $X$, with no compatibility equation. For maps $A\to S$ and $B\to S$, restrict to the subset of pairs with the same image in $S$; a map into that subset is the same data plus the equation. Draw the three legs of a cone on this cospan and show that the leg to $S$ follows from the other two. The reusable step is identifying the data and equations, not merely naming the shape.

<a id="problem-4-1"></a>

**Problem 4.1 [Core: basic shapes] ★**

- **(a)** Construct products, equalizers, coproducts, and coequalizers in Set.
- **(b)** Construct the pullback of group homomorphisms as the subgroup of pairs with the same image.
- **(c)** Identify limits and colimits in a preorder as greatest lower and least upper bounds of the objects in the diagram, when these bounds exist.

<a id="prep-top-maps"></a>

**Prerequisite problem: test maps through a subspace or quotient ★.** Recall the [definition of continuity](#prep-top).

- **(a)** For a subset $A\subset X$, prove a map $Y\to A$ is continuous iff its composite into $X$ is continuous.
- **(b)** For a surjection $q:X\to Q$, declare $U\subseteq Q$ open iff $q^{-1}U$ is open; verify the topology axioms and prove a map $Q\to Y$ is continuous iff its composite with $q$ is continuous.
- **(c)** Identify the opposite directions of the two tests.

<a id="problem-4-2"></a>

**Problem 4.2 [Transfer: topology of maps] ★★**

- **(a)** For maps $X\to Y_i$ to topological spaces, put the coarsest topology on $X$ making all maps continuous and prove its initial mapping property.
- **(b)** Dually, for maps $Y_i\to X$ put the finest topology making the maps continuous and prove its final mapping property.
- **(c)** Derive the product, subspace, quotient, and coproduct topologies as special cases.
- **(d)** Glue two copies of $[0,1]$ at a chosen endpoint by a pushout and exhibit a homeomorphism to $[0,2]$. (A subset of $[0,2]$ is open iff its intersections with $[0,1]$ and $[1,2]$ are open in those subspaces.)
- **(e)** *(Cells.)* Show that the coequalizer of the two maps $\{*\}\rightrightarrows[0,1]$ picking out $0$ and $1$ is homeomorphic to $S^1$. Show that the pushout of $\{*\}\leftarrow S^{n-1}\hookrightarrow D^n$ is homeomorphic to $S^n$. In each case construct a continuous bijection from the pushout onto the sphere (for $D^n$, try $x\mapsto\big(\sin(\pi\lvert x\rvert)\,x/\lvert x\rvert,\,-\cos(\pi\lvert x\rvert)\big)$, sending $0$ to the south pole). Conclude with three compactness facts from later sections: $[0,1]$ and $D^n\subseteq[-1,1]^n$ are compact, and quotients of compact spaces are compact ([compactness prerequisite](#prep-compact)(a)–(c) in 12B); and a continuous bijection from a compact space to a Hausdorff space is a homeomorphism (part (c) of the [Urysohn prerequisite](#prep-urysohn) in 12E). Then define *attaching an $n$-cell* to $X$ along $\varphi:S^{n-1}\to X$ as the pushout of $X\xleftarrow{\varphi}S^{n-1}\hookrightarrow D^n$. Let the wedge $S^1\vee S^1$ be the pushout of $S^1\leftarrow\{*\}\to S^1$, with loops $a,b$. Describe the torus as the result of attaching one $2$-cell to $S^1\vee S^1$ along the loop $b^{-1}a^{-1}ba$ (the boundary of the square read as $a$, $b$, $a^{-1}$, $b^{-1}$; path notation of 2.8), and prove it is homeomorphic to $S^1\times S^1$ by the same argument.

<a id="problem-4-3"></a>

**Problem 4.3 [Core: constructing arbitrary small limits] ★★**

- **(a)** For $D:J\to\mathcal C$, produce two maps from $\prod_j Dj$ to $\prod_{a:i\to j}Dj$: one uses a projection followed by $D(a)$, the other just a projection. Show their equalizer is a limit, including for the empty diagram.
- **(b)** Dualize.
- **(c)** Deduce the set construction as compatible tuples and the colimit construction as a disjoint union modulo identifications along arrows.

<a id="problem-4-4"></a>

**Problem 4.4 [Core: pasting pullbacks and detecting monos] ★★**

- **(a)** Consider two adjacent commuting squares in which the right square is a pullback. Prove that the outer rectangle is a pullback iff the left square is.
- **(b)** Prove that $f$ is monic iff the square with two identity sides over $f$ is a pullback. Deduce that a pullback of a mono is a mono.
- **(c)** Interpret inverse images of subsets, subgroups, and open subspaces as pullbacks, and check that taking inverse images along a composite is an instance of (a).

**Bridge: an arrow between two limits.** Let $u:D\Rightarrow E$ be a natural transformation of diagrams of the same shape. Compose each leg of the limit of $D$ with the corresponding component of $u$. Check compatibility at one diagram arrow and obtain the induced map to the limit of $E$. Prove the map for a composite of transformations is the composite of the induced maps. Use this construction in the next problem for one arrow of the indexing category $A$.

<a id="problem-4-5"></a>

**Problem 4.5 [Core: pointwise limits] ★★★**

- **(a)** If the necessary limits exist in $\mathcal C$, form a limit of $J\to\operatorname{Fun}(A,\mathcal C)$ at each object of $A$. Use the universal property at the target of each $A$-arrow to define the functor on maps.
- **(b)** Prove functoriality, naturality of the limit legs, and the universal property.
- **(c)** Dualize; specialize to the one-arrow quiver and to presheaves.

<a id="problem-4-6"></a>

**Problem 4.6 [Transfer: invariants and coinvariants] ★★**

Regard $V$ as a diagram of vector spaces indexed by $BG$.

- **(a)** Identify its limit with $V^G=\{v:gv=v\}$ and colimit with $V_G=V/\langle gv-v\rangle$.
- **(b)** For a finite $G$-set, find bases in terms of orbits for both constructions on $k[X]$. For an infinite $G$-set explain why only finite orbits contribute to invariants.
- **(c)** Compute the comparison $V^G\hookrightarrow V\twoheadrightarrow V_G$ (inclusion followed by projection) on the orbit-sum basis and predict the characteristic-dependent failure.

<a id="prep-ideals"></a>

**Prerequisite problem: sums and intersections of ideals ★.** For ideals $I,J$ of a commutative ring $R$, write $I+J=\{i+j\}$ and $IJ$ for the ideal generated by products.

- **(a)** Prove $I+J$ and $I\cap J$ are ideals and $IJ\subseteq I\cap J$.
- **(b)** For $R=\mathbb Z$, $I=m\mathbb Z$, $J=n\mathbb Z$, identify $I+J$, $I\cap J$, and $IJ$ in terms of $\gcd$ and $\operatorname{lcm}$. Deduce Bézout's identity: $\gcd(m,n)=am+bn$ for some integers $a,b$.
- **(c)** If $I+J=R$, prove $IJ=I\cap J$ by writing $1=i+j$.

<a id="problem-4-7"></a>

**Problem 4.7 [Two proofs: the Chinese remainder theorem] ★★**

If $\gcd(m,n)=1$, then $\mathbb Z/mn\cong\mathbb Z/m\times\mathbb Z/n$ as rings; more generally, $R/(I\cap J)\cong R/I\times R/J$ when $I+J=R$.

- **(a) Traditional.** Using $1=i+j$, show that $x=bi+aj$ reduces to $a$ modulo $I$ and $b$ modulo $J$. Deduce surjectivity of $R\to R/I\times R/J$, compute its kernel, and apply the first isomorphism theorem.
- **(b) Categorical.** Without assuming $I+J=R$, prove that the square with corners $R/(I\cap J)$, $R/I$, $R/J$, and $R/(I+J)$ is a pullback of rings. Then show that when $I+J=R$ the base is the zero ring, and that a pullback over a terminal object is a product.
- **(c) Compare.** Which proof gives a formula for the inverse? Which proves something when $I+J\ne R$? Compute both sides of (b) for $R=\mathbb Z$, $I=4\mathbb Z$, $J=6\mathbb Z$. Looking ahead to 12D, interpret (b) as gluing two closed pieces of $\operatorname{Spec}R$ along their intersection.

<a id="prep-product"></a>

**Prerequisite problem: what can a basic open observe? ★.** For a family of spaces give $\prod_i X_i$ the topology whose basic opens constrain only finitely many coordinates by open sets.

- **(a)** Prove the basic opens cover the product and are closed under finite intersections.
- **(b)** Prove continuity into this topology is equivalent to continuity of each coordinate.
- **(c)** In $\{0,1\}^{\mathbb N}$, with discrete factors, prove that strings eventually equal to zero form a dense subset. Explain why density here is a finite-observation property.

<a id="problem-4-8"></a>

**Problem 4.8 [Transfer: compatible residues] ★★**

- **(a)** Construct $\varprojlim_n\mathbb Z/p^n\mathbb Z$ with componentwise ring operations.
- **(b)** Prove that reduction maps give a dense image of $\mathbb Z$ when the limit is given the subspace topology in the product of discrete factors.
- **(c)** Show every compatible family has a unique digit expansion in the sense of compatible partial sums. Do not assume ordinary real convergence.

<a id="problem-4-9"></a>

**Problem 4.9 [Two proofs and Core: preservation, reflection, creation] ★★★**

A functor preserves a limit if it sends a limiting cone to a limiting cone; it reflects limits if an already specified cone is limiting whenever its image is limiting. Use the following strict version of creation: each limiting cone on an image diagram lifts uniquely to a cone, and that lifted cone is limiting.

- **(a) Traditional.** Construct the product and the equalizer of groups directly, verify the group axioms, and check the universal properties.
- **(b) Categorical.** Show that the forgetful functor from groups to sets creates small limits by transporting componentwise operations. Deduce (a) and the existence of all small limits of groups at once.
- **(c) Compare.** Which parts of (b) carry over without change to rings, modules, and monoids, and which parts of (a) would have to be redone for each? Find a coproduct of groups that the forgetful functor does not preserve, and explain why (b) says nothing about colimits.
- **(d)** Show that the forgetful functor from Top preserves products and does not reflect them.

<a id="problem-4-10"></a>

**Problem 4.10 [Core: limits represent cones] ★★★**

Fix a small $J$ and write $\Delta:\mathcal C\to\operatorname{Fun}(J,\mathcal C)$ for the constant-diagram functor.

- **(a)** A natural transformation $\Delta X\Rightarrow D$ is a cone; check the equivalence including the case of an empty diagram. Show that precomposition makes $X\mapsto\operatorname{Nat}(\Delta X,D)$ a presheaf.
- **(b)** Prove that a limiting cone with vertex $L$ represents it, and conversely recover the limiting cone from the universal element.
- **(c)** Suppose every $D$ has a chosen limit. Use Yoneda or the bridge before 4.5 to prove that these choices form a functor $\lim$ and that the representing bijection is also natural in $D$.
- **(d)** Dualize.

The two natural bijections you have proved are exactly $\operatorname{colim}\dashv\Delta\dashv\lim$ in the language of Chapter 5. This problem does not assume any theorem about adjoints.

**Exit.** Prove that for any $Y$, the covariant hom-functor $\mathcal C(Y,-)$ preserves limits. Write the corresponding colimit statement for the contravariant hom-functor and explain why it reverses arrows.

<a id="chapter-5"></a>

# Chapter 5. Adjunctions, tensor–Hom, induction, and Galois theory

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[5.1](#problem-5-1), [5.2](#problem-5-2)**: Build examples, then prove equivalence of the hom-set, unit–counit, and universal-arrow descriptions.
- **[5.3](#problem-5-3), [5.4](#problem-5-4)**: Derive tensor–Hom and both adjoints of restriction of scalars. Induction will be reconstructed in Chapter 11.
- **[5.5](#problem-5-5), [5.6](#problem-5-6), [5.7](#problem-5-7)**: Prove preservation by adjoints, characterize fully faithful right adjoints using the counit, and compose adjunctions with their chosen unit and counit.
- **Two proofs:** [5.7](#problem-5-7) proves transitivity of induction twice; [5.8](#problem-5-8) proves the fundamental theorem of Galois theory twice.

**Definitions.** $L:\mathcal A\to\mathcal B$ is left adjoint to $R:\mathcal B\to\mathcal A$ if $\mathcal B(LA,B)\cong\mathcal A(A,RB)$ naturally in both variables. We call the arrow $A\to RB$ corresponding to $f:LA\to B$ under the bijection its *mate*, and conversely (other names are *adjunct* and *transpose*; in the literature "mates" usually refers to a more general correspondence of natural transformations between two adjunctions). The unit $\eta:1\Rightarrow RL$ and counit $\varepsilon:LR\Rightarrow1$ are the mates of identity maps. A subcategory is reflective if its inclusion is a right adjoint. A universal arrow from $A$ to $R$ is an initial object of $(A\downarrow R)$. Here $A$ denotes the functor picking out $A$ from the terminal category. Its objects are arrows $A\to RB$, compared by maps in $\mathcal B$.

**Worked example: free versus forgotten.** A map from the free vector space $k[X]$ to $V$ is determined by an arbitrary function $X\to U(V)$, by the [free-module problem](#prep-free). At $X$ the unit sends $x$ to the basis element $[x]$. At $V$ the counit $k[U(V)]\to V$ evaluates each basis symbol $[v]$ at $v$. Compare $[v+w]$ with $[v]+[w]$ before and after evaluation. This is both an example of an adjunction and a preview of the relations the counit identifies.

<a id="prep-group-quotient"></a>

**Prerequisite problem: when cosets form a group ★★.** Recall the [coset calculation](#prep-cosets). A subgroup $N$ is normal if conjugation by every element preserves it. A kernel is the subgroup of elements sent to the identity.

- **(a)** Prove that the formula $(gH)(g'H)=gg'H$ defines a group law precisely when $H$ is normal. As a counterexample, use the subgroup of $S_3$ generated by the swap of the first two letters.
- **(b)** Check that a group homomorphism with $H$ in its kernel factors uniquely through $G/H$ when $H$ is normal.
- **(c)** Prove that the subgroup generated by all $xyx^{-1}y^{-1}$ is normal and is the smallest normal subgroup with abelian quotient.

<a id="problem-5-1"></a>

**Problem 5.1 [Core: examples before identities] ★★**

- **(a)** Build adjunctions for abelianization, for discrete and indiscrete topologies, and for the free monoid (finite words, including the empty word, with concatenation).
- **(b)** For preorders show that $L\dashv R$ means $La\le b\iff a\le Rb$.
- **(c)** Apply (b) to direct and inverse image on powersets; exhibit also the right adjoint to inverse image and describe its use of whole fibers. Interpret the three functors as the quantifiers $\exists$, substitution, and $\forall$ on predicates.
- **(d)** A space is locally path-connected if every neighborhood of a point contains a path-connected open neighborhood. On the full subcategory of locally path-connected spaces, prove that the path-component functor $\pi_0$ of 2.9 is left adjoint to the discrete-space functor: show that path components are open, so a continuous map into a discrete space is the same as a function on $\pi_0$. Show that the restriction is needed: on the topologist's sine curve $X$ (the closure in $\mathbb R^2$ of the graph $\{(x,\sin(1/x)):0<x\le1\}$, which is the graph together with the segment $\{0\}\times[-1,1]$), every map to a discrete space is constant, yet $\pi_0$ has two elements. For the first claim, a continuous map to a discrete space is constant on the path-connected graph, hence on its closure (1.13(c)). For the second, suppose a path $\gamma$ starts on the segment and ends on the graph; let $t_0$ be the last time $\gamma$ lies on the segment, and use the oscillation of $\sin(1/x)$ near $x=0$ to contradict continuity of the second coordinate of $\gamma$ at $t_0$. *(Discussion.)* On all of $\mathbf{Top}$ the discrete-space functor has no left adjoint at all: a right adjoint preserves products (5.5), but a product of infinitely many two-point discrete spaces, such as $\{0,1\}^{\mathbb N}$, is not discrete.

<a id="problem-5-2"></a>

**Problem 5.2 [Core: the calculus of mates] ★★★**

- **(a)** Use naturality to prove the forward map sends $f$ to $Rf\,\eta_A$ and the backward map sends $g$ to $\varepsilon_B\,Lg$.
- **(b)** Derive both triangle identities. Conversely use the triangles to prove the formulas give inverse bijections.
- **(c)** Starting from universal arrows for all objects, construct $L$ on maps and prove the resulting adjunction.

<a id="problem-5-3"></a>

**Problem 5.3 [Core: tensor–Hom and change of scalars] ★★★**

- **(a)** For commutative $R$ establish $\operatorname{Hom}_R(M\otimes_R N,P)\cong\operatorname{Hom}_R(N,\operatorname{Hom}_R(M,P))$ by sending a bilinear map to its curried form; check naturality in all three variables, including the contravariant ones.
- **(b)** For a possibly noncommutative ring map $R\to S$, prove
$$S\otimes_R-\ \dashv\ \operatorname{Res}^S_R\ \dashv\ \operatorname{Hom}_R({}_R S,-).$$
For the noncommutative tensor, use the abelian group on pairs modulo additivity and $(sr,m)=(s,rm)$, with the action of $S$ on the first factor. For the left adjoint use the map $f\mapsto(m\mapsto f(1\otimes m))$. For the right adjoint use $(s\phi)(t)=\phi(ts)$ and evaluation at $1$. Verify balancing and linearity without commuting factors.
- **(c)** Recall [ring localization](#prep-localization). For commutative $R$ and multiplicative $T$, define $T^{-1}M$ using fractions $m/t$ with $m/t=m'/t'$ iff $u(t'm-tm')=0$ for some $u\in T$. Identify $T^{-1}R\otimes_R M$ with $T^{-1}M$ by explicit inverse maps.

**Bridge: decide which action is on which side.** In $k[G]\otimes_{k[H]}V$, the left $G$-action multiplies the first factor on the left; the relation is $gh\otimes v=g\otimes hv$. Write down how multiplying by $s\in G$ respects that relation. For the coset calculation in the next problem, reuse the [coset decomposition](#prep-cosets): choose representatives of left cosets $gH$ and express any basis element of $k[G]$ uniquely as a representative times $h\in H$. This constructs an inverse instead of only a surjection.

<a id="problem-5-4"></a>

**Problem 5.4 [Transfer: induction and coinduction] ★★**

For $H\le G$ apply 5.3 to $k[H]\to k[G]$. Write $\operatorname{Ind}_H^G=k[G]\otimes_{k[H]}-$, $\operatorname{Res}^G_H$ for restriction, and $\operatorname{Coind}_H^G=\operatorname{Hom}_{k[H]}(k[G],-)$.

- **(a)** Write both reciprocity bijections and their inverses.
- **(b)** Prove $\operatorname{Ind}_H^G k\cong k[G/H]$ by mapping $g\otimes1$ to $[gH]$. For a $G$-representation $W$, deduce that maps $k[G/H]\to W$ correspond to $W^H$.
- **(c)** Find coinduction from the trivial subgroup as a space of functions on $G$; compare its underlying vector space with induction when $G$ is infinite.

<a id="problem-5-5"></a>

**Problem 5.5 [Core: adjoints preserve the correct side] ★★**

- **(a)** Prove that a right adjoint sends limiting cones to limiting cones by transporting the defining hom-set bijections. Dualize.
- **(b)** Identify coinvariants and invariants as the left and right adjoints of the trivial-action functor.
- **(c)** Conclude that tensor preserves cokernels and Hom in the second variable preserves kernels in module categories.
- **(d)** Exhibit a left adjoint from this chapter that does not preserve an equalizer.

<a id="problem-5-6"></a>

**Problem 5.6 [Transfer: reflections and fixed points] ★★**

- **(a)** Prove the inclusion of abelian groups in groups is reflective.
- **(b)** For any fully faithful right adjoint, prove its counit is invertible by comparing arrows with the hom-set bijection.
- **(c)** For an adjunction between preorders, show $RL$ is extensive and monotone and satisfies $RLRL(a)\sim RL(a)$; on a poset this is idempotence. Prove also $LRL\sim L$ and $RLR\sim R$, and deduce that $L$ and $R$ restrict to mutually inverse maps, up to $\sim$, between the elements of the form $Rb$ and those of the form $La$ (the *closed* elements); on posets these are inverse bijections.
- **(d)** Compare with topological closure on the poset of subsets.

<a id="problem-5-7"></a>

**Problem 5.7 [Two proofs and Core: adjunctions compose; transitivity of induction] ★★★**

- **(a) Core.** Given $L_1\dashv R_1$ between $\mathcal A,\mathcal B$ and $L_2\dashv R_2$ between $\mathcal B,\mathcal C$, use two hom-set bijections to prove $L_2L_1\dashv R_1R_2$. Derive its unit and counit by taking mates of identities one adjunction at a time.
- **(b) Core.** For ring maps $R\to S\to T$, identify the natural isomorphism $T\otimes_S(S\otimes_R M)\cong T\otimes_RM$, $t\otimes(s\otimes m)\mapsto ts\otimes m$, as the unique one compatible with the units of the two adjunctions to $\operatorname{Res}^T_R$, by checking its effect on the unit. (Without that condition it is not unique: its negative is another natural isomorphism.)
- **(c) Traditional.** For $K\le H\le G$, prove $\operatorname{Ind}_H^G\operatorname{Ind}_K^H V\cong\operatorname{Ind}_K^GV$ by choosing coset representatives for $G/H$ and $H/K$ and showing their products represent $G/K$.
- **(d) Categorical.** Deduce the same isomorphism from (a) and $\operatorname{Res}^H_K\operatorname{Res}^G_H=\operatorname{Res}^G_K$, without any cosets.
- **(e) Compare.** Which proof shows the isomorphism is natural in $V$ without extra work? Which one tells you a basis? Give the analogous one-line proof for coinduction.

<a id="prep-fields"></a>

**Prerequisite problem: field extensions and degree ★★.** A field extension $L/K$ is a field $L$ containing $K$; its degree $[L:K]$ is $\dim_KL$. An element $\alpha\in L$ is algebraic over $K$ if it is a root of a nonzero polynomial in $K[x]$; its minimal polynomial is the monic one of least degree. $K(\alpha)$ is the smallest subfield containing $K$ and $\alpha$. $\operatorname{Aut}(L/K)$ is the group of field automorphisms of $L$ fixing $K$ pointwise.

- **(a)** Prove the tower law $[M:K]=[M:L][L:K]$ by multiplying bases.
- **(b)** Using the universal property of $K[x]$ and the [module quotient problem](#prep-modules), prove $K(\alpha)\cong K[x]/(m)$ for the minimal polynomial $m$, and $[K(\alpha):K]=\deg m$. You will need that $K[x]$ is a principal ideal domain (use the division algorithm) and that $(m)$ is maximal because $m$ is irreducible. (An ideal $\mathfrak m$ of a commutative ring $R$ is *maximal* if it is proper and contained in no larger proper ideal. Prove that $R/\mathfrak m$ is a field iff $\mathfrak m$ is maximal, and that in a principal ideal domain, for $m\ne0$, $(m)$ is maximal iff $m$ is irreducible.)
- **(c)** Prove that $K$-embeddings $K(\alpha)\to M$ correspond to roots of $m$ in $M$, so there are at most $\deg m$ of them.
- **(d)** Compute $\operatorname{Aut}(\mathbb Q(\sqrt2)/\mathbb Q)$ and $\operatorname{Aut}(\mathbb Q(\sqrt[3]2)/\mathbb Q)$. Compare their orders with the degrees.

<a id="prep-artin"></a>

**Prerequisite problem: Dedekind independence and Artin's theorem ★★★.**

- **(a)** *(Dedekind.)* Prove that distinct field homomorphisms $\sigma_1,\ldots,\sigma_n:L\to M$ are linearly independent over $M$. Take a shortest nontrivial relation $\sum c_i\sigma_i=0$, evaluate at $xy$ and at $y$ times $\sigma_1(x)$, and subtract to obtain a shorter one.
- **(b)** *(Artin.)* Let $H$ be a finite group of automorphisms of $L$ and $L^H$ its fixed field. Prove $[L:L^H]\ge|H|$: if $b_1,\ldots,b_m$ were a basis with $m<|H|$, solve $\sum_{\sigma\in H}x_\sigma\sigma(b_i)=0$ nontrivially and contradict (a).
- **(c)** Prove $[L:L^H]\le|H|$: given $n>|H|$ elements $a_j$, find a nontrivial solution of $\sum_j\sigma^{-1}(a_j)y_j=0$ for all $\sigma\in H$ with the fewest nonzero entries, normalize one entry to $1$, and apply each $\tau\in H$ to show all entries lie in $L^H$.
- **(d)** Conclude $[L:L^H]=|H|$, and that $|\operatorname{Aut}(L/K)|\le[L:K]$ for finite $L/K$. (For the second claim finiteness of $\operatorname{Aut}(L/K)$ is not yet known, so do not apply (b) to it. Instead note that distinct $K$-automorphisms are $L$-linearly independent, by (a), in the $L$-vector space of $K$-linear maps $L\to L$, which has dimension $[L:K]$.)

<a id="prep-galois"></a>

**Prerequisite problem: splitting fields and Galois extensions ★★★.** A finite extension $L/K$ is **Galois** if $L^{\operatorname{Aut}(L/K)}=K$. A splitting field of $f\in K[x]$ is an extension generated by roots of $f$ over which $f$ factors into linear factors.

- **(a)** Using Artin's theorem, prove $L/K$ is Galois iff $|\operatorname{Aut}(L/K)|=[L:K]$.
- **(b)** For $f$ of degree $n$, construct a splitting field by adjoining one root at a time with $K[x]/(m)$, and show its degree is at most $n!$.
- **(c)** *(Challenge ★★★: extending isomorphisms.)* Let $\phi:K\to K'$ be a field isomorphism, $f\in K[x]$, and $L,L'$ splitting fields of $f$ and of $\phi f$. Prove by induction on $[L:K]$ that $\phi$ extends to an isomorphism $L\to L'$, and that it has at most $[L:K]$ extensions, with exactly $[L:K]$ if $f$ has distinct roots. At each step use part (c) of the [field prerequisite](#prep-fields).
- **(d)** Deduce that a splitting field of a polynomial with distinct roots is Galois. Conversely, if $L/K$ is Galois with group $G$, show that for each $\alpha\in L$ the polynomial $\prod_{\beta\in G\alpha}(x-\beta)$ has coefficients in $K$ and distinct roots, and deduce that $L$ is a splitting field of such a polynomial (take the product of the *distinct* polynomials among these, as $\alpha$ runs over a $K$-basis of $L$; distinct orbits are disjoint, so the product still has distinct roots).
- **(e)** Deduce that if $L/K$ is Galois and $K\subseteq E\subseteq L$, then $L/E$ is Galois.
- **(f)** Show $L=\mathbb Q(\sqrt[3]2,\omega)$, with $\omega$ a primitive cube root of unity, is Galois over $\mathbb Q$ of degree $6$. Exhibit $\operatorname{Aut}(L/\mathbb Q)\cong S_3$ by its action on the three cube roots of $2$.

<a id="prep-nullstellensatz"></a>

**Prerequisite problem: Hilbert's Nullstellensatz over $\mathbb C$ (Challenge ★★★).** For an ideal $I\subseteq\mathbb C[x_1,\ldots,x_n]$ let $V(I)\subseteq\mathbb C^n$ be its common zeros; for $X\subseteq\mathbb C^n$ let $I(X)$ be the ideal of polynomials vanishing on $X$. The radical of $I$ is $\sqrt I=\{f:f^m\in I\text{ for some }m\}$.

- **(a)** Using Zorn's lemma, prove every proper ideal of a ring lies in a maximal ideal.
- **(b)** *(Weak Nullstellensatz.)* Let $\mathfrak m$ be maximal and $K=\mathbb C[x_1,\ldots,x_n]/\mathfrak m$. Show $K$ has countable dimension over $\mathbb C$. If some $t\in K$ were not in $\mathbb C$, show $t$ is transcendental over $\mathbb C$, using that $\mathbb C$ is algebraically closed: **Theorem (cited)** (fundamental theorem of algebra; any complex analysis text, for example Ahlfors, *Complex Analysis*, via Liouville's theorem): every nonconstant complex polynomial has a root. Show also that the uncountably many elements $1/(t-c)$, $c\in\mathbb C$, are linearly independent (compare poles). Deduce $K=\mathbb C$, so $\mathfrak m=(x_1-a_1,\ldots,x_n-a_n)$, and $V(I)\ne\varnothing$ for every proper ideal $I$.
- **(c)** *(Rabinowitsch's trick.)* If $f$ vanishes on $V(I)$, the ideal generated by $I$ and $1-yf$ in $\mathbb C[x_1,\ldots,x_n,y]$ has no zeros. Write $1=\sum g_ih_i+g(1-yf)$ with $h_i\in I$, substitute $y=1/f$, and clear denominators to get $f^m\in I$. Conclude $I(V(I))=\sqrt I$.
- **(d)** **Theorem (cited).** The same holds over every algebraically closed field (Zariski's lemma; see Atiyah–Macdonald, *Introduction to Commutative Algebra*, Ch. 5 and 7).

<a id="problem-5-8"></a>

**Problem 5.8 [Two proofs: the fundamental theorem of Galois theory] ★★★**

For a field extension $L/K$ with $G=\operatorname{Aut}(L/K)$, let $\operatorname{Fix}(H)=L^H$ for subgroups $H$ and $\operatorname{Gal}(E)=\operatorname{Aut}(L/E)$ for intermediate fields $E$. The fundamental theorem: if $L/K$ is finite Galois, $\operatorname{Fix}$ and $\operatorname{Gal}$ are mutually inverse inclusion-reversing bijections.

- **(a) Traditional.** Using the [Galois prerequisites](#prep-galois): for $E$, show $\operatorname{Fix}\operatorname{Gal}(E)=E$ because $L/E$ is Galois. For $H$, show $H\subseteq\operatorname{Gal}\operatorname{Fix}(H)$ and compare orders using Artin's theorem.
- **(b) Categorical.** For *any* extension, prove $H\subseteq\operatorname{Gal}(E)$ iff $E\subseteq\operatorname{Fix}(H)$, so $\operatorname{Fix}$ and $\operatorname{Gal}$ form an adjunction between subgroups and the opposite of intermediate fields. Apply 5.6(c) to get $\operatorname{Fix}\operatorname{Gal}\operatorname{Fix}=\operatorname{Fix}$, $\operatorname{Gal}\operatorname{Fix}\operatorname{Gal}=\operatorname{Gal}$, and a bijection between closed subgroups and closed fields. Then show that the two facts used in (a) say exactly that, for finite Galois $L/K$, *every* subgroup and *every* intermediate field is closed.
- **(c) Normality as naturality.** Prove $\sigma\operatorname{Fix}(H)=\operatorname{Fix}(\sigma H\sigma^{-1})$ for $\sigma\in G$. Deduce that normal subgroups correspond to intermediate fields mapped to themselves by every $\sigma$. For such a normal $H$ with $E=\operatorname{Fix}(H)$, show that restriction $G\to\operatorname{Aut}(E/K)$ is surjective (extend automorphisms using part (c) of the [Galois prerequisite](#prep-galois)) with kernel $H$, and deduce that $E/K$ is Galois with group $G/H$.
- **(d) Compare.** For $\mathbb Q(\sqrt[3]2)/\mathbb Q$, which is not Galois, what does (b) still give? Apply the formal part of (b) to the pair $V(S)$, $I(X)$ between ideals of $k[x_1,\ldots,x_n]$ and subsets of $k^n$. Use the [Nullstellensatz prerequisite](#prep-nullstellensatz) to identify the closed ideals as the radical ideals when $k=\mathbb C$. Which content of the fundamental theorem is formal and which is field theory?

<a id="prep-metric"></a>

**Prerequisite problem: metric spaces and completeness ★★.** A metric space has a distance $d\ge0$ that is symmetric, zero exactly on the diagonal, and satisfies the triangle inequality. Its open sets are the unions of open balls $B(x,r)=\{y:d(x,y)<r\}$; metric spaces are Hausdorff. A sequence is Cauchy if $d(x_m,x_n)\to0$ as $m,n\to\infty$; the space is complete if every Cauchy sequence converges. A map is $1$-Lipschitz if $d(fx,fy)\le d(x,y)$.

- **(a)** Prove that $1$-Lipschitz maps send Cauchy sequences to Cauchy sequences and are continuous.
- **(b)** Show $\mathbb Q$ is not complete. Taking as the definition of $\mathbb R$ an ordered field in which every nonempty bounded-above set has a least upper bound, prove $\mathbb R$ is complete: a Cauchy sequence is bounded, and it converges to $\sup_n\inf_{k\ge n}x_k$.
- **(c)** Prove a closed subset of a complete space is complete, and that in a metric space limits of sequences are unique.

<a id="problem-5-9"></a>

**Problem 5.9 [Transfer: completion is a reflection] ★★★**

Let $\mathbf{Met}_1$ have metric spaces as objects and $1$-Lipschitz maps as arrows.

- **(a)** Construct $\widehat X$ as Cauchy sequences modulo $\lim d(x_n,y_n)=0$, with $d([x_n],[y_n])=\lim d(x_n,y_n)$. Prove the limit exists, the metric is well defined, and $X\to\widehat X$ is an isometric embedding with dense image.
- **(b)** Prove $\widehat X$ is complete.
- **(c)** Prove that complete spaces form a reflective subcategory with unit $X\to\widehat X$. For uniqueness of extensions reuse the density argument of 1.13.
- **(d)** Show that completion is *not* a reflection if arrows are merely continuous maps: $(0,1]$ is homeomorphic to the complete space $[1,\infty)$, and $\sin(1/x)$ does not extend to $[0,1]$. What does this say about which category "completeness" belongs to?

<a id="problem-5-10"></a>

**Problem 5.10 [Extension: an adjoint existence proof] ★★★**

Call a set of objects weakly initial if at least one maps to each object.

- **(a)** In a complete locally small category with such a set, take its product $W$, then the simultaneous equalizer $i:I\to W$ of all endomorphisms of $W$ with $1_W$. Show $W$ is weakly initial; choose $r:W\to I$ and deduce $ri=1_I$.
- **(b)** Show every endomorphism of $I$ is the identity by using $iur$ for $u:I\to I$. Equalize any two parallel maps out of $I$ and use weak initiality to prove they are equal. Conclude $I$ is initial.
- **(c)** Apply this lemma to $(B\downarrow R)$ for a limit-preserving $R:\mathcal A\to\mathcal B$ with $\mathcal A$ complete and both categories locally small. Verify completeness of each comma category and state the solution-set hypothesis that makes $R$ a right adjoint.

**Exit.** Choose $H=C_2$ inside $S_3$. Describe the $G$-action on the three cosets and compute maps from the induced trivial representation to the trivial representation. Do the computation both by using the permutation basis and by reciprocity.


<a id="chapter-6"></a>

# Chapter 6. Exactness, splitting, and Maschke's theorem

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[6.1](#problem-6-1), [6.2](#problem-6-2)**: Establish abelian-category examples and prove equivalent tests for a split exact sequence.
- **[6.3](#problem-6-3)**: Translate kernel and cokernel preservation into one-sided exactness. Keep the integer counterexample for Chapter 10.
- **[6.6](#problem-6-6), [6.7](#problem-6-7), [6.8](#problem-6-8)**: Construct the snake connecting map, derive the five lemma and the free-module test, and prove categorical image–coimage comparison in any abelian category.
- **Two proofs:** [6.3](#problem-6-3) (right exactness), [6.4](#problem-6-4) (Maschke, where the classical proof wins), and [6.7](#problem-6-7) (computing tensors without elements).

**Definitions.** A zero object is both initial and terminal, and the zero map factors through it. A kernel is an equalizer of a map with zero; a cokernel is the dual. A biproduct is a finite product and coproduct with compatible projections and inclusions, satisfying $p_i i_j=0$ for $i\ne j$ and $p_i i_i=1$. An additive category has abelian group hom-sets, bilinear composition, and finite biproducts. An abelian category is additive, has kernels and cokernels, and every mono is a kernel and every epi a cokernel. Write $\operatorname{im}f=\ker(\operatorname{coker}f)$. A sequence is exact at $B$ if the image of the incoming map is the kernel of the outgoing map as a subobject of $B$. An additive functor is left exact if a short exact sequence $0\to A\to B\to C\to0$ gives $0\to FA\to FB\to FC$ exact, and right exact with the dual convention.

<a id="problem-6-1"></a>

**Problem 6.1 [Core: modules are abelian] ★★**

- **(a)** Construct zero maps, biproducts, kernels, and cokernels in modules over an arbitrary ring.
- **(b)** Verify that mono and epi mean injective and surjective using a map out of the regular module and a quotient by the image. Show every mono is a kernel and every epi a cokernel.
- **(c)** Prove pointwise kernels and cokernels give an abelian category of quiver representations, and show exactness is pointwise.
- **(d)** For the one-arrow quiver, exhibit an epimorphism with pointwise sections but no section of diagrams: use $(k\xrightarrow{1}k)\to(k\to0)$.

<a id="problem-6-2"></a>

**Problem 6.2 [Core: split exactness] ★★**

- **(a)** In a short exact sequence of modules prove equivalence of a section of the quotient, a retraction of the inclusion, and a compatible isomorphism of the middle term with a direct sum. Give formulas constructing each from the others.
- **(b)** Repeat for representations, using only equivariant maps.
- **(c)** Revisit the two nonsplit maps from Problem 1.19.

**Bridge: the other half of an exact sequence.** Check exactness of $0\to K\to B\to C\to0$ in modules by identifying the injection with the kernel of the quotient, and the quotient with the cokernel of the injection. A functor preserving kernels gives the first identification, but the last map need not be onto. Conversely, preserving cokernels supplies the quotient, but need not supply an injection. First compute $\operatorname{Hom}_{\mathbb Z}(\mathbb Z/2,\mathbb Z)$ from the [module quotient problem](#prep-modules) and $(\mathbb Z/2)\otimes_{\mathbb Z}\mathbb Z$ from 3.4; label which input the next problem changes.

<a id="problem-6-3"></a>

**Problem 6.3 [Two proofs: one-sided exactness of tensor and Hom] ★★**

Let $M$ be a module over a commutative ring $R$ and $0\to A\xrightarrow{i}B\xrightarrow{p}C\to0$ exact.

- **(a) Traditional.** Prove $M\otimes A\to M\otimes B\to M\otimes C\to0$ is exact by hand: surjectivity on pure tensors, and exactness in the middle by constructing an inverse to $(M\otimes B)/\operatorname{im}(M\otimes A)\to M\otimes C$ from a bilinear map $M\times C\to(M\otimes B)/\operatorname{im}$, checking independence of the lift of $c$.
- **(b) Categorical.** Use preservation of kernels and cokernels from Problem 5.5 to prove both the right exactness of $M\otimes-$ and the left exactness of $\operatorname{Hom}(M,-)$.
- **(c) Compare.** Which step of (a) is the statement "a left adjoint preserves cokernels"? Which proof also handles $\operatorname{Hom}$ without new work?
- **(d) The failures.** Apply both functors with $M=\mathbb Z/2$ to $0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$. Write all terms and maps. Locate the failure of injectivity for tensor and of surjectivity for Hom.
- **(e)** Call a module flat if tensoring with it is exact. Prove $T^{-1}R$ is flat. By 5.3(c) (check that its isomorphism is natural in $M$) and right exactness, it suffices to show that $M\mapsto T^{-1}M$ preserves injections; use the fraction criterion ($m/t=0$ iff some element of $T$ annihilates $m$). (Problem 9.7 gives a second proof.)

<a id="problem-6-4"></a>

**Problem 6.4 [Two proofs: Maschke's theorem] ★★★**

Let $G$ be finite with $|G|$ invertible in $k$. Maschke's theorem: every invariant subspace of a representation has an invariant complement. A representation is *irreducible* if it is nonzero and has no invariant subspaces other than $0$ and itself, and *semisimple* if every invariant subspace has an invariant complement.

- **(a) Traditional (averaging).** Take a linear retraction $p:V\to W$ onto an invariant subspace. Prove $\pi=|G|^{-1}\sum_g gpg^{-1}$ is an equivariant retraction. For finite-dimensional $V$, deduce a decomposition into irreducibles by induction on dimension.
- **(b) Categorical.** Let $e=|G|^{-1}\sum_g g$. Prove $e$ is a natural idempotent on every representation with image $V^G$, and deduce that the invariants functor is exact. Using $\operatorname{Hom}_G(V,W)=\operatorname{Hom}_k(V,W)^G$ (Problem 8.2 makes this precise), deduce that $\operatorname{Hom}_G(V,-)$ is exact for every $V$, hence every short exact sequence of representations splits.
- **(c)** Prove that $V^G\to V_G$ (the comparison of 4.6(c)) is invertible, giving the inverse explicitly.
- **(d) Compare.** The averaging operator appears in both proofs. Which proof is shorter? Which one generalizes directly to the statement "all higher $\operatorname{Ext}$ groups vanish" (Problem 10.6), and which one tells you an explicit complement? Where exactly does each proof fail in characteristic dividing $|G|$?

<a id="problem-6-5"></a>

**Problem 6.5 [Transfer: modular failure] ★★**

In characteristic $2$:

- **(a)** Exhibit $0\to k\to k[C_2]\to k\to0$ with trivial end actions. Show the first map sends $1$ to $1+s$ and the last is augmentation. Use Problem 1.18 to prove nonsplitting.
- **(b)** Compute both invariants and coinvariants of all three objects and the induced maps. Which map becomes zero in each case?

**Bridge: practice a lift with its ambiguity.** In a short exact row $0\to A\xrightarrow{i}B\xrightarrow{q}C\to0$, a lift of $x\in C$ exists because $q$ is surjective. Two lifts differ by a unique $i(a)$ because $i$ is injective with image $\ker q$. In the two-row diagram below, track this difference down the vertical maps before trying to prove exactness. It is the reason the connecting map takes values in a quotient rather than in $A'$ itself.

<a id="problem-6-6"></a>

**Problem 6.6 [Core: snake lemma by lifting] ★★★**

Consider a commutative diagram of two short exact rows $0\to A\to B\to C\to0$ and $0\to A'\to B'\to C'\to0$, with vertical maps $a,b,c$.

- **(a)** For $x\in\ker c$, lift $x$ to $B$; its image in $B'$ comes from $A'$. Define $\delta(x)$ to be this class in $\operatorname{coker}a$. Prove choice independence.
- **(b)** Produce the six terms from $\ker a$ through $\operatorname{coker}c$. Prove exactness at each internal term, and injectivity and surjectivity at the ends.
- **(c)** Check naturality in maps of diagrams.
- **(d)** *(Discussion.)* The snake lemma holds in every abelian category, but the elementwise proof does not apply there directly. **Theorem (cited)** (Freyd–Mitchell embedding; Weibel, *An Introduction to Homological Algebra*, 1.6): every small abelian category admits a fully faithful exact functor to a category of modules. Explain how this theorem transfers your proof to any abelian category, and why this is a case where the elementwise proof is the better one to learn first.

<a id="problem-6-7"></a>

**Problem 6.7 [Core and Two proofs: the five lemma, and checking on free modules] ★★★**

- **(a)** From the snake lemma, deduce that in a map of short exact sequences, if two of the three vertical maps are isomorphisms then so is the third.
- **(b)** Prove the five lemma by a direct chase.
- **(c)** Let $F,G$ be right exact additive functors from $R$-modules to abelian groups that preserve arbitrary direct sums, and let $\theta:F\Rightarrow G$ be natural with $\theta_R$ an isomorphism. Using a free presentation $R^{(J)}\to R^{(I)}\to M\to0$, prove that $\theta_M$ is an isomorphism for every $M$.
- **(d) Two proofs.** Apply (c) to obtain second proofs of $(R/I)\otimes_RN\cong N/IN$ (compare 3.4) and $T^{-1}R\otimes_RM\cong T^{-1}M$ (compare 5.3). Compare with the original proofs: which required constructing an explicit inverse, and which only checked one module?

<a id="problem-6-8"></a>

**Problem 6.8 [Core: categorical images in modules and beyond] ★★★**

Define $\operatorname{coim}f=\operatorname{coker}(\ker f)$.

- **(a)** Construct the canonical map $\operatorname{coim}f\to\operatorname{im}f$ using the kernel and cokernel properties; first explain why the composite from $\ker f$ into $\operatorname{im}f$ vanishes. In modules identify the comparison with the isomorphism of the [module quotient problem](#prep-modules).
- **(b)** In an abelian category show the induced map $X\to\operatorname{im}f$ is epic. If $h:\operatorname{im}f\to Z$ annihilates it, factor through $k=\ker h$. Write $i:\operatorname{im}f\to Y$ for the image inclusion, and express the composite mono $ik$ as the kernel of some $q:Y\to Q$. Show $qf=0$, hence $q$ factors through $\operatorname{coker}f$, so $qi=0$. Factor $i$ through $ik$ and use that $i$ is monic to show $k$ is a split epi. Deduce $h=0$. Explain why testing against zero suffices to prove epicness in an additive category.
- **(c)** Dualize to show $\operatorname{coim}f\to Y$ is monic. Deduce the comparison is both monic and epic, hence an isomorphism: in an abelian category a mono is a kernel, and if it is epic the map of which it is a kernel must be zero.

This bridges the elementwise notion of image and categorical exactness.

**Exit.** A left adjoint need not preserve monos, but induction along a subgroup inclusion does. Prove $k[G]$ is free as a right $k[H]$-module by choosing representatives for $G/H$, and conclude induction is exact. Does the proof use semisimplicity?

<a id="chapter-7"></a>

# Chapter 7. Monads and their algebras

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[7.1](#problem-7-1), [7.2](#problem-7-2)**: Derive monads from adjunctions and recover actual algebraic operations from the monad laws.
- **[7.3](#problem-7-3), [7.4](#problem-7-4)**: Construct the Kleisli and free–forgetful adjunctions, then the comparison functor; prove the algebra forgetful functor creates limits.

**Definitions.** A monad $(T,\eta,\mu)$ has an endofunctor $T$, unit $1\Rightarrow T$, multiplication $T^2\Rightarrow T$, and identities $\mu T\mu=\mu\mu T$ and $\mu T\eta=1_T=\mu\eta T$. A $T$-algebra $(X,a)$ satisfies $a\eta_X=1$ and $aTa=a\mu_X$; maps obey $fa=bTf$. Write $\mathcal C^T$ for the category of such algebras.

**Worked example: distinguish the two levels of words.** If $X=\{a,b\}$, then $[[a,b],[],[a]]$ is an element of $T^2X$, a word whose letters are themselves words in $X$. The multiplication $T^2X\to TX$ sends it to $[a,b,a]$. The two maps $TX\to T^2X$ send $[a,b]$ respectively to $[[a,b]]$ and $[[a],[b]]$. Find which is $\eta_{TX}$ and which is $T\eta_X$. This typing check matters when the same two maps appear in the abstract unit laws.

<a id="problem-7-1"></a>

**Problem 7.1 [Core: flattening] ★★**

- **(a)** From $L\dashv R$, set $T=RL$ and $\mu=R\varepsilon L$. Use the triangles for the unit laws and naturality of the counit for associativity.
- **(b)** In the free monoid case spell out each law with words of words, including empty words.

<a id="problem-7-2"></a>

**Problem 7.2 [Transfer: recover the operations] ★★**

- **(a)** For the word monad an algebra evaluates words. Define a binary operation by evaluation on two-letter words and a unit by evaluation on the empty word. Derive associativity and unit laws by flattening. Prove that this recovers monoids and homomorphisms.
- **(b)** Repeat for $T(X)=G\times X$, with $\eta_X(x)=(1,x)$ and $\mu_X(g,(h,x))=(gh,x)$, to recover $G$-sets.
- **(c)** For the free $R$-module monad use finite formal linear combinations; recover zero, addition, and scalar multiplication from the empty sum, $x+y$, and $rx$, and derive their axioms by comparing flattened expressions.

<a id="problem-7-3"></a>

**Problem 7.3 [Core: two adjunctions] ★★**

- **(a)** In the Kleisli category let maps $X\to Y$ be maps $X\to TY$ in $\mathcal C$ and compose $f,g$ by $\mu_ZTg f$. Verify the category axioms and construct the adjunction using the unit.
- **(b)** In $\mathcal C^T$ construct the free algebra $(TX,\mu_X)$ and show free and forgetful are adjoint by extending $X\to Y$ to $TX\to Y$.
- **(c)** Prove both adjunctions yield $T$.

<a id="problem-7-4"></a>

**Problem 7.4 [Core: comparison and limits] ★★★**

- **(a)** For $L\dashv R$ show that $B\mapsto(RB,R\varepsilon_B)$ is a functor to $\mathcal C^{RL}$. Call the adjunction monadic if this comparison is an equivalence.
- **(b)** Show that the algebra forgetful functor creates limits: for a limiting cone with vertex $P$, build $TP\to P$ by composing each $T$-applied projection with the corresponding algebra map. Check the laws after the projections.
- **(c)** Contrast this with colimits, using the forgetful functor from monoids and a pair of singleton monoids.

<a id="problem-7-5"></a>

**Problem 7.5 [Transfer: closure operators] ★★**

- **(a)** Show that a monad on a poset is exactly a monotone, extensive, idempotent map, because parallel arrows are equal.
- **(b)** Describe the algebra category as the fixed subposet and recover its reflection.
- **(c)** For subsets of a space identify the reflection and characterize joins among closed sets.

<a id="prep-probability"></a>

**Prerequisite problem: finite probability and Markov chains ★.** A finitely supported probability distribution on $X$ is a function $p:X\to[0,1]$, nonzero at finitely many points, with $\sum_xp(x)=1$. A Markov kernel from $X$ to $Y$ assigns to each $x$ a distribution $f(x)$ on $Y$; write $f(x)(y)$ for the transition probability.

- **(a)** For a function $f:X\to Y$, define the pushforward of $p$ and check that it is a distribution.
- **(b)** For kernels $f:X\rightsquigarrow Y$ and $g:Y\rightsquigarrow Z$, prove that $(g\circ f)(x)(z)=\sum_y f(x)(y)\,g(y)(z)$ is a kernel (the Chapman–Kolmogorov formula), and that composition of kernels is associative.
- **(c)** For a two-state chain with transition matrix $P$, interpret $n$-step transitions as $P^n$.

<a id="problem-7-6"></a>

**Problem 7.6 [Transfer: probability as a monad] ★★**

Let $D(X)$ be the finitely supported probability distributions on $X$, with $\eta_X(x)=\delta_x$ and $\mu_X(\Phi)(x)=\sum_p\Phi(p)\,p(x)$ for a distribution $\Phi$ on distributions.

- **(a)** Make $D$ a functor by pushforward and verify the monad laws. Interpret $\mu$ as "average of averages".
- **(b)** Show that Kleisli maps $X\to D(Y)$ are Markov kernels and that Kleisli composition is the Chapman–Kolmogorov formula of the prerequisite problem.
- **(c)** A $D$-algebra structure $a$ on $X$ gives binary operations $x+_\lambda y=a(\lambda\delta_x+(1-\lambda)\delta_y)$ for $\lambda\in[0,1]$. Use the unit law to prove $x+_1y=x$ and $x+_\lambda x=x$, and the associativity law to prove $(x+_\lambda y)+_\mu z=x+_{\lambda\mu}(y+_\nu z)$ with $\nu=\mu(1-\lambda)/(1-\lambda\mu)$ when $\lambda\mu\ne1$. Show that every convex subset of a real vector space is a $D$-algebra via barycenters.
- **(d)** Identify the algebras of the covariant powerset monad (union as multiplication) as complete join-semilattices, and the algebra maps as the maps preserving arbitrary joins. Compare with (c): which "operations" does each monad encode?

**Reading gate.** You can continue to Chapter 8 without the next problem. Before attempting it, use the free-monoid counit to explain why the two maps $LTX\rightrightarrows LX$ can differ even though both flatten or evaluate words. One uses the free algebra, the other a specified algebra structure on $X$. In the proof, keep separate the split coequalizer in the underlying category and the coequalizer in the source of the right adjoint.

<a id="problem-7-7"></a>

**Problem 7.7 [Extension: guided monadicity] ★★★**

A split coequalizer of $f,g:B\rightrightarrows C$ consists of $q:C\to D$, $s:D\to C$, $t:C\to B$ with $qf=qg$, $qs=1$, $ft=1$, $gt=sq$.

- **(a)** Show these equations imply the coequalizer property and are preserved by any functor.
- **(b)** Prove the following sufficient form of Beck's theorem: if $R$ reflects isomorphisms, the source of $R$ has coequalizers of pairs whose images admit split coequalizers, and $R$ preserves those coequalizers, then the comparison is an equivalence.
  - For an algebra $(X,a)$ form the pair $LTX\rightrightarrows LX$ given by $\varepsilon_{LX}$ and $La$. After $R$ its split coequalizer is $a:TX\to X$, with $s=\eta_X$ and $t=\eta_{TX}$. Show the coequalizer lifts the algebra.
  - For $X=RB$, compare with $\varepsilon_B$ and use reflection of isomorphisms to show that every $B$ has this presentation.
  - Use the presentations and the adjunction to lift an algebra morphism uniquely.

**Exit.** Identify the operations an algebra must have for the monad $G\times-$ and compare the two free constructions on a one-element set: free $G$-set and free $k[G]$-module.

<a id="chapter-8"></a>

# Chapter 8. Monoidal and closed categories

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[8.1](#problem-8-1)**: Construct the structural maps and check the monoidal axioms on generators. General coherence is a cited theorem; 8.1(e) proves the case of associators alone.
- **[8.2](#problem-8-2), [8.5](#problem-8-5)**: Prove closedness by constructing the right adjoint in representations and then recognizing the same pattern in order.
- **[8.6](#problem-8-6)**: Identify monoid objects in several settings and recover monads as monoids under endofunctor composition.
- **Two proofs:** [8.7](#problem-8-7) (Eckmann–Hilton). [8.4](#problem-8-4) explains *why* characters are traces.

**Definitions.** A monoidal category has a bifunctor $\otimes$, unit $I$, and natural isomorphisms $\alpha:(A\otimes B)\otimes C\to A\otimes(B\otimes C)$, $\lambda:I\otimes A\to A$, $\rho:A\otimes I\to A$. The pentagon equates the three-step reassociation $(((AB)C)D)\to((A(BC))D)\to(A((BC)D))\to(A(B(CD)))$ and the two-step reassociation $(((AB)C)D)\to((AB)(CD))\to(A(B(CD)))$, with juxtaposition denoting tensor. The triangle says $(1\otimes\lambda)\alpha=\rho\otimes1$ on $(A\otimes I)\otimes B$. A braiding is a natural exchange $A\otimes B\to B\otimes A$ obeying the two hexagons: moving an object past a tensor of two agrees with moving it past the factors successively, with the appropriate reassociations. A symmetry is a braiding whose reverse is its inverse. **Theorem (cited)** (Mac Lane's coherence theorem; *Categories for the Working Mathematician*, VII.2): canonical composites of associators and unitors between two parenthesizations and unit insertions of the same ordered list agree. A monoid object has multiplication and unit obeying associative and unit diagrams. In a symmetric monoidal category, closedness means $A\otimes-$ has a right adjoint $[A,-]$ for each $A$; a category with finite products is *cartesian closed* if this holds for $\otimes=\times$.

<a id="problem-8-1"></a>

**Problem 8.1 [Core: coherence on generators] ★★**

- **(a)** Construct associators and unitors in sets with cartesian product and in modules with tensor. For modules prove the two tensor parenthesizations each represent trilinear maps.
- **(b)** Verify the pentagon and triangle on tuples or pure tensors.
- **(c)** Construct the symmetry and check both hexagons.
- **(d)** State how coherence changes the way you write a five-fold product; explain why it does not make a nontrivial permutation the identity.
- **(e)** *(Challenge ★★★: coherence for associators.)* Ignore units. For a word in $n$ letters, call a bracketing *right-normal* if it has the form $A_1\otimes(A_2\otimes(\cdots))$. Show every bracketing is joined to the right-normal one by a sequence of *forward* steps, each an associator $\alpha$ applied to a subword. Define a rank that strictly decreases under each forward step: for example $r(u\otimes v)=r(u)+r(v)+\lvert u\rvert-1$, with $r=0$ on single letters and $\lvert u\rvert$ the number of letters, so that $\alpha_{X,Y,Z}$ lowers $r$ by $\lvert X\rvert$. By induction on rank, prove that any two forward sequences from a bracketing to the right-normal one compose to the same map. When two different first steps are possible, they act on disjoint subwords (use functoriality of $\otimes$), or one acts inside a factor that the other moves (use naturality of $\alpha$), or they overlap in a four-letter subword (use the pentagon); in each case close the diamond and apply the induction hypothesis to the two new bracketings. Deduce that any two composites of associators and their inverses between the same bracketings agree.

**Bridge: what closedness must represent.** A bilinear map $A\times B\to C$ corresponds to a map $B\to[A,C]$ by fixing the second input. If the bilinear map is equivariant for a simultaneous action on both inputs, calculate the value of its curried map at $gb$ and then at $a$. This calculation determines which action to put on the Hom space and why an inverse occurs in its argument.

<a id="problem-8-2"></a>

**Problem 8.2 [Transfer: tensor of representations] ★★**

- **(a)** Define the diagonal action $g(v\otimes w)=gv\otimes gw$. Verify the monoidal and symmetric maps are equivariant and the unit is trivial $k$.
- **(b)** For $\operatorname{Hom}_k(V,W)$ set $(g\phi)(v)=g\phi(g^{-1}v)$. Prove this defines an action and that currying restricts to an isomorphism on intertwiners.
- **(c)** Prove $\operatorname{Hom}_G(V,W)=\operatorname{Hom}_k(V,W)^G$.

<a id="problem-8-3"></a>

**Problem 8.3 [Transfer: character as a computational invariant] ★★**

For finite-dimensional representations define the character $\chi_V(g)=\operatorname{tr}g$.

- **(a)** Show it is constant on conjugacy classes, additive on direct sums and short exact sequences, and multiplicative on tensor products.
- **(b)** For a finite $G$-set $X$, compute the character of $k[X]$ as the number of fixed points interpreted in $k$.
- **(c)** Show that in characteristic $2$ the split and nonsplit extensions from Chapter 6 have identical characters, and in fact both characters are identically zero. Do not assume that characters classify representations in arbitrary characteristic.

<a id="prep-trace"></a>

**Prerequisite problem: trace and tensor bases ★.**

- **(a)** Prove $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ and deduce that the trace of an endomorphism is independent of basis.
- **(b)** If $e_i$ and $f_j$ are bases of $V$ and $W$, prove the $e_i\otimes f_j$ form a basis of $V\otimes W$, using the universal property and the dual basis.
- **(c)** For finite-dimensional $V$ with dual basis $e^i$, prove $\sum_ie_i\otimes e^i\in V\otimes V^*$ does not depend on the basis.

<a id="problem-8-4"></a>

**Problem 8.4 [Transfer: duals and traces] ★★★**

In a symmetric monoidal category, $V$ is *dualizable* if there are $\mathrm{ev}:V^*\otimes V\to I$ and $\mathrm{coev}:I\to V\otimes V^*$ satisfying the two zigzag identities: $(1_V\otimes\mathrm{ev})(\mathrm{coev}\otimes1_V)=1_V$ and $(\mathrm{ev}\otimes1_{V^*})(1_{V^*}\otimes\mathrm{coev})=1_{V^*}$, up to associators and unitors.

- **(a)** Prove that in $\mathbf{Vect}_k$ the dualizable objects are exactly the finite-dimensional spaces.
- **(b)** Define $\operatorname{tr}(f)=\mathrm{ev}\circ\sigma\circ(f\otimes1)\circ\mathrm{coev}:I\to I$ for $f:V\to V$, and show it equals the matrix trace. Conclude $\dim V=\operatorname{tr}(1_V)$, and that $\dim k[C_p]=0$ in characteristic $p$.
- **(c)** In representations, show that a finite-dimensional $V$ is dualizable with the contragredient action, and that the categorical trace of the action of $g$ is $\chi_V(g)$. Deduce the multiplicativity in 8.3(a) from the monoidal structure.
- **(d)** Compare the zigzags with the triangle identities of 5.2: show that $V^*\otimes-\dashv V\otimes-$, with unit $\mathrm{coev}\otimes1$ and counit $\mathrm{ev}\otimes1$ (up to associators and unitors), the triangle identities being the zigzags. Then use the symmetry $\sigma$ to deduce also $V\otimes-\dashv V^*\otimes-$.

<a id="problem-8-5"></a>

**Problem 8.5 [Transfer: order as logic] ★★**

A Heyting algebra is a bounded distributive lattice in which $a\wedge-$ has a right adjoint $a\Rightarrow-$.

- **(a)** Derive $b\le a\Rightarrow c$ iff $a\wedge b\le c$, and deduce that $a\wedge-$ preserves all existing joins.
- **(b)** On the opens of a space prove $U\Rightarrow V=\operatorname{int}((X\setminus U)\cup V)$.
- **(c)** Give an example distinguishing $U\cup(U\Rightarrow\varnothing)$ from $X$: the law of excluded middle fails.

<a id="problem-8-6"></a>

**Problem 8.6 [Core: monoids in different categories] ★★**

- **(a)** Identify monoid objects in cartesian sets, in $R$-modules, and in endofunctors under composition.
- **(b)** For endofunctors, define the tensor on natural transformations by horizontal composition and verify the interchange law $(\beta'\circ\alpha')\ast(\beta\circ\alpha)=(\beta'\ast\beta)\circ(\alpha'\ast\alpha)$.
- **(c)** Derive the monad laws as the monoid axioms.
- **(d)** For modules identify the monoid objects as associative unital $R$-algebras and say what imposing commutativity adds.

<a id="prep-homotopy"></a>

**Prerequisite problem: homotopy groups and topological groups ★★.** Recall $\Pi_1$ from 2.8. Write $\pi_1(X,x)$ for the automorphism group of $x$ in $\Pi_1(X)$. A topological group is a group with a topology for which multiplication and inversion are continuous.

- **(a)** Show that a path $\gamma:x\to y$ induces an isomorphism $\pi_1(X,x)\cong\pi_1(X,y)$.
- **(b)** Define $\pi_2(X,x)$ as homotopy classes of maps $[0,1]^2\to X$ sending the boundary to $x$, with homotopies fixing the boundary. Define the *horizontal* and *vertical* concatenations of squares and show each gives a group structure (reuse the reparametrization argument of 2.8).
- **(c)** Show that $\mathbb R$, $S^1\subset\mathbb C$, and $\operatorname{GL}_n(\mathbb R)$ are topological groups.

<a id="problem-8-7"></a>

**Problem 8.7 [Two proofs: Eckmann–Hilton] ★★★**

Theorem: the fundamental group of a topological group $G$ at the identity is abelian.

- **(a) Traditional.** For loops $\alpha,\beta$ at $1$, write down an explicit homotopy from $\alpha\cdot\beta$ (concatenation) to $\beta\cdot\alpha$, passing through the pointwise product $t\mapsto\alpha(t)\beta(t)$. Hint: first show $\alpha\cdot\beta\simeq\alpha\beta$ pointwise using $\alpha\cdot c\simeq\alpha$ for the constant loop $c$.
- **(b) Categorical.** Suppose a set carries two binary operations $\circ,\ast$, each with a two-sided unit, satisfying $(a\ast b)\circ(c\ast d)=(a\circ c)\ast(b\circ d)$. Prove that the two units coincide, that $\circ=\ast$, and that the operation is commutative. Apply this to concatenation and pointwise multiplication of loops in $G$.
- **(c) Compare.** Which homotopies in (a) are hidden in the interchange law of (b)? Use (b) to show also: (i) a monoid object in the category of monoids is a commutative monoid; (ii) $\pi_2(X,x)$ is abelian, using horizontal and vertical concatenation; (iii) the endomorphisms of the unit object in a monoidal category form a commutative monoid. Why does the traditional proof of (ii) take a page of pictures?

<a id="problem-8-8"></a>

**Problem 8.8 [Transfer: exponentials and where they fail] ★★★**

- **(a)** Prove that $\mathbf{Set}$ is cartesian closed with $[A,B]=B^A$, and that $\mathbf{Cat}$ (small categories) is cartesian closed: $\operatorname{Fun}(A\times B,C)\cong\operatorname{Fun}(B,\operatorname{Fun}(A,C))$, naturally in $B$ and $C$.
- **(b)** In $\mathbf{Top}$, show that if $X\times-$ had a right adjoint it would preserve all colimits, in particular quotient maps (which are coequalizers).
- **(c)** *(Challenge ★★★.)* Let $q:\mathbb R\to\mathbb R/\mathbb Z$ collapse the integers to one point. Prove $1_{\mathbb Q}\times q$ is not a quotient map. Choose irrationals $c_n\to0$ indexed by $n\in\mathbb Z$ (for example $c_0=\sqrt2$ and $c_n=\sqrt2/|n|$), and let $W=\{(x,y):|y-n|<\min(\tfrac12,|x-c_n|)\text{ for some }n\}\subseteq\mathbb Q\times\mathbb R$. Show $W$ is open and saturated, but that its image contains no product neighborhood of $(0,[\mathbb Z])$: rationals $x$ close to $c_n$ squeeze the allowed width around the integer $n$. Conclude $\mathbf{Top}$ is not cartesian closed.
- **(d)** *(Challenge ★★★.)* A space is compact if every open cover has a finite subcover; see the [compactness prerequisite](#prep-compact) in 12B for the Heine–Borel theorem for $[0,1]$ and the tube lemma. Call $X$ *locally compact* if every neighborhood of each point contains a compact neighborhood; closed intervals have this property. For spaces $X,Z$, give $C(X,Z)$ the compact-open topology, generated by the sets $\{f:f(K)\subseteq U\}$ with $K$ compact and $U$ open. If $X$ is locally compact Hausdorff, prove that evaluation $C(X,Z)\times X\to Z$ is continuous, and that currying is a bijection $C(Y\times X,Z)\cong C(Y,C(X,Z))$ natural in $Y$ and $Z$. Conclude that $-\times X$ is a left adjoint. For evaluation at $(f,x)$ with $f(x)\in U$, choose a compact neighborhood $K\subseteq f^{-1}U$ of $x$ and use the open set $\{g:g(K)\subseteq U\}\times\operatorname{int}K$. For currying a continuous $F:Y\times X\to Z$, show $\{y:F(\{y\}\times K)\subseteq U\}$ is open by the tube argument of 12B; observe that uncurrying $g:Y\to C(X,Z)$ is evaluation composed with $g\times1_X$.
- **(e)** Explain why algebraic topologists replace $\mathbf{Top}$ by a cartesian closed category of compactly generated spaces, in which the analogue of (d), with the compactly generated product and mapping space, holds for every $X$ (**Theorem (cited)**; Strickland, *The category of CGWH spaces*).

<a id="problem-8-9"></a>

**Problem 8.9 [Transfer: suspension and loops] ★★★**

A pointed space is a space with a chosen base point; pointed maps and pointed homotopies preserve it. In this problem write $I=[0,1]$ (not the monoidal unit). For a pointed space $(X,x_0)$, the **reduced suspension** $\Sigma X$ is the quotient of $X\times I$ that collapses $X\times\{0,1\}\cup\{x_0\}\times I$ to the base point. For $(Y,y_0)$, the **loop space** $\Omega Y$ is the subspace of $C(I,Y)$ (compact-open topology, 8.8(d)) of loops at $y_0$, based at the constant loop. Write $[A,B]_*$ for pointed homotopy classes of pointed maps.

- **(a)** Using 8.8(d) with the locally compact Hausdorff space $I$, and the quotient test for maps out of $\Sigma X$ ([topologies from maps](#prep-top-maps)), prove that pointed maps $\Sigma X\to Y$ correspond bijectively to pointed maps $X\to\Omega Y$, naturally in $X$ and $Y$.
- **(b)** By 8.8(d), $-\times I$ is a left adjoint, so it preserves quotient maps by the argument of 8.8(b). Use this to show that $q\times1_I$ is a quotient map for the quotient $q:X\times I\to\Sigma X$, and deduce a natural bijection $[\Sigma X,Y]_*\cong[X,\Omega Y]_*$.
- **(c)** Concatenation of loops makes $[X,\Omega Y]_*$ a group, naturally in $X$. Transport it to $[\Sigma X,Y]_*$. When $X=\Sigma W$, the other suspension coordinate gives a second group structure. Use (b), and the fact that a composite of quotient maps is a quotient map, to identify pointed maps $\Sigma^2W\to Y$ with maps $W\times I^2\to Y$ constant on $W\times\partial I^2\cup\{w_0\}\times I^2$. Check the interchange law and apply 8.7(b) to prove that $[\Sigma^2W,Y]_*$ is abelian; check the continuity of concatenation and of its homotopies after uncurrying, by (a) and the [pasting lemma](#prep-pasting). Compare with 8.7(c)(ii).
- **(d)** Explain why (a) is already an adjunction $\Sigma\dashv\Omega$ on all pointed spaces: the only exponent used is $I$, which is locally compact Hausdorff. Then explain what does need the cartesian closed category of 8.8(e): replacing $I$ by an arbitrary space $A$ (for example $A=\mathbb Q$, using 8.8(c)), and upgrading the bijection of (a) to a homeomorphism of pointed mapping spaces.

**Exit.** Compare $k[G]\otimes_{k[H]}V$ with $V\otimes_k W$ by writing the action and the balancing condition in each. Explain why merely changing the base of the second tensor to $k[G]$ does not supply its diagonal action.

<a id="chapter-9"></a>

# Chapter 9. Filtered colimits, finality, ends, and coends

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[9.1](#problem-9-1), [9.2](#problem-9-2)**: Prove eventual equality and use it to prove finite-limit commutation in sets and exactness in modules.
- **[9.3](#problem-9-3), [9.4](#problem-9-4)**: Prove the finality theorem and apply it to compute a stalk using a neighborhood basis.
- **[9.5](#problem-9-5), [9.6](#problem-9-6)**: Construct ends and coends, identify natural transformations and evaluations by them, and recover balancing as a coend relation. These are needed for 11.5, which gives an alternate construction of the Kan extension of 11.2.
- **Two proofs:** [9.7](#problem-9-7) reproves flatness of localization with no fraction calculation.

**Definitions.** A category $J$ is filtered if it is nonempty, every pair of objects admits arrows into a common object, and every pair of parallel arrows becomes equal after postcomposition. A category is connected if it is nonempty and any two objects are joined by a zigzag. A functor $u:J\to I$ is final if each $(i\downarrow u)$ is nonempty and connected. An end of $H:A^{op}\times A\to\mathcal C$ is universal among families $E\to H(a,a)$ with the two composites to $H(a,b)$ equal for each $f:a\to b$. A coend is dual: the family $H(a,a)\to Q$ makes equal the two composites out of $H(b,a)$.

**Worked example: quotients need eventual comparison.** Form the sequence $\mathbb Z\xrightarrow{2}\mathbb Z\xrightarrow{2}\cdots$ starting at stage $0$. A stage-$n$ integer $x$ represents $x/2^n$ in $\mathbb Z[1/2]$. Two representatives give the same fraction iff they become equal at some common stage: at stage $m\ge n,n'$ compare $2^{m-n}x$ with $2^{m-n'}x'$. Show these fractions satisfy the colimit property using compatible maps out of the stages. The next problem identifies what replaces the largest of two stages for a general filtered category.

<a id="problem-9-1"></a>

**Problem 9.1 [Core: eventual equality] ★★★**

- **(a)** In a filtered colimit of sets prove two representatives are equal iff some arrows to a common stage make their images equal.
- **(b)** Show this relation is transitive using filteredness for objects and for parallel arrows. Explain why using only the common-object axiom can fail.
- **(c)** For a filtered diagram of modules define addition and scalar multiplication on representatives and prove well-definedness.

<a id="problem-9-2"></a>

**Problem 9.2 [Core: filtered colimits and exactness] ★★★**

- **(a)** Show that filtered colimits in Set commute with terminal objects and finite products by transporting finitely many representatives to a common stage.
- **(b)** Prove the equalizer case by detecting an equality at a later stage. Deduce commutation with finite limits.
- **(c)** For a filtered diagram of short exact sequences of modules prove the colimit sequence exact by lifting elements to stages and using eventual equality.
- **(d)** Contrast with colimits indexed by the empty category.

<a id="problem-9-3"></a>

**Problem 9.3 [Core: finality] ★★★**

Let $D:I\to\mathcal C$ and let $u:J\to I$ be final.

- **(a)** Extend a cocone on $Du$ to a cocone on $D$ by choosing an object of $(i\downarrow u)$ for each $i$. Use connectedness for independence of the choice and derive compatibility in $i$.
- **(b)** Prove the extended cocone is unique, and conclude $\operatorname{colim}Du\cong\operatorname{colim}D$.
- **(c)** Show the even-indexed subsequence is final in the increasing sequence of natural numbers; state the dual result for inverse limits.

<a id="problem-9-4"></a>

**Problem 9.4 [Transfer: stalks] ★★**

For a presheaf $F$ on a space and point $x$, index neighborhoods by reverse inclusion, so transitions are restrictions.

- **(a)** Prove the index is filtered and define the stalk $F_x$ as the colimit.
- **(b)** For continuous real-valued functions show equality of germs is equality on a neighborhood, not just equality at $x$.
- **(c)** Prove any neighborhood basis gives the same stalk by finality.
- **(d)** Deduce that pointwise short exact sequences of presheaves of modules give short exact sequences on stalks.

**Bridge: variance in an end.** If $f:a\to b$, the two arrows into $H(a,b)$ start at *different* diagonal entries: $H(1,f):H(a,a)\to H(a,b)$ and $H(f,1):H(b,b)\to H(a,b)$. Substitute $H(a,b)=\mathcal C(Fa,Gb)$; equality after the two projections says $G(f)u_a=u_bF(f)$. Write the dual diagram out of $H(b,a)$ before constructing the coend. For the equalizer formula you will need one product over objects and another over arrows.

<a id="problem-9-5"></a>

**Problem 9.5 [Core: ends and coends by equalizers] ★★**

- **(a)** Construct the end as an equalizer between products indexed by objects and arrows. Dualize for the coend.
- **(b)** For $F,G:A\to\mathcal C$ show $\int_a\mathcal C(Fa,Ga)\cong\operatorname{Nat}(F,G)$ by writing the end condition.
- **(c)** For a presheaf $P$ and $a\in A$, prove $\int^b P(b)\times A(a,b)\cong P(a)$ by evaluating $[x,f]\mapsto P(f)x$ and constructing the inverse using $1_a$.

<a id="problem-9-6"></a>

**Problem 9.6 [Transfer: balanced tensor as a coend] ★★**

Regard a monoid $M$ as a one-object category. Let $U$ be a right $k[M]$-module and $V$ a left one. Let the bifunctor have value $U\otimes_k V$, with the contravariant action on $U$ and covariant action on $V$.

- **(a)** Compute the coend in vector spaces as the quotient by $um\otimes v-u\otimes mv$.
- **(b)** Prove these relations for $m\in M$ imply balancing for all of $k[M]$.
- **(c)** Compare with the componentwise end condition for intertwining maps.

<a id="problem-9-7"></a>

**Problem 9.7 [Two proofs: localization is exact] ★★★**

Theorem: for multiplicative $T\subseteq R$, the functor $M\mapsto T^{-1}M$ is exact; equivalently, $T^{-1}R$ is flat.

- **(a) Traditional.** Recall the fraction proof of 6.3(e).
- **(b) Categorical.** Let $\mathcal I_T$ have objects $t\in T$ and an arrow $u:t\to t'$ for each $u\in T$ with $tu=t'$, composing by multiplication. Send every object to $M$ and the arrow $u$ to multiplication by $u$. Prove $\mathcal I_T$ is filtered. Parallel arrows $u,u':t\to t'$ need not be equal, since only $t(u-u')=0$ is known; equalize them by postcomposing with $t:t'\to t't$. Prove that $[m]_t\mapsto m/t$ identifies the colimit with $T^{-1}M$, comparing eventual equality with the fraction relation. Deduce exactness from 9.2.
- **(c) Compare.** Where does the "extra factor $u$" in the fraction relation appear in (b)? Recover the worked example $\mathbb Z[1/2]$. Which proof shows that *any* filtered colimit of flat modules is flat?

<a id="problem-9-8"></a>

**Problem 9.8 [Extension: finitely presented means compact] ★★★**

- **(a)** Prove that if $M$ is finitely presented, then $\operatorname{Hom}_R(M,-)$ commutes with filtered colimits. Do $R$ first, then finite free modules, then presentations, using left exactness of Hom and 9.2.
- **(b)** Show that $\operatorname{Hom}_{\mathbb Z}(\mathbb Q,-)$ does not commute with the colimit of $\mathbb Z\xrightarrow{2}\mathbb Z\xrightarrow{3}\mathbb Z\xrightarrow{4}\cdots$, whose colimit is $\mathbb Q$.
- **(c)** Explain why "$\operatorname{Hom}(M,-)$ commutes with filtered colimits" is the categorical meaning of "finitely many generators and relations".

**Exit.** A simplicial object is a functor $\Delta^{op}\to\mathcal C$, where $\Delta$ has finite nonempty totally ordered sets $[n]=\{0,\ldots,n\}$ and monotone maps. Make a simplicial set of strings of composable arrows in a small category by letting each monotone map reselect vertices and compose intervening arrows (use identities for repetitions). Prove functoriality. Relate strings of length two in the one-object case to multiplication. This is the nerve construction.

<a id="chapter-10"></a>

# Chapter 10. Resolutions, Tor, Ext, and group cohomology

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[10.1](#problem-10-1)**: Prove homology is functorial and homotopy invariant on chain maps; construct the long exact sequence.
- **[10.2](#problem-10-2), [10.3](#problem-10-3)**: Prove resolution comparison up to homotopy before using a chosen resolution to define Tor and Ext.
- **[10.4](#problem-10-4), [10.5](#problem-10-5)**: Read failure of exactness through connecting maps, then prove that degree-one Ext classifies extensions. Use the result in the modular problems.
- **Two proofs:** [10.9](#problem-10-9) classifies extensions of the trivial representation by cocycles and by Ext.

**Definitions.** A chain complex has maps $d_n:C_n\to C_{n-1}$ with $d^2=0$ and homology $H_n=\ker d_n/\operatorname{im}d_{n+1}$. A chain map commutes with $d$; chain maps are homotopic if $f-g=dh+hd$ for maps $h_n:C_n\to D_{n+1}$.

**Worked example: cycles are not homology classes yet.** Take the complex with $C_2=\mathbb Z$, $C_1=\mathbb Z^2$, $C_0=\mathbb Z$, $d_2(n)=(2n,0)$ and $d_1(x,y)=y$. The cycles in degree one are $(x,0)$, while the boundaries are $(2n,0)$. Thus $H_1\cong\mathbb Z/2$. The endomorphisms $1$ and $-1$ of this complex induce the same maps on homology. In fact $1-(-1)=dh+hd$ for $h_1(x,y)=x$ and $h_0(z)=(0,2z)$. Check the equation degree by degree. Read this as an explicit reason that two different maps agree after passing to classes, not as a definition of equality of chain maps.

<a id="problem-10-1"></a>

**Problem 10.1 [Core: homology is a functor] ★★**

- **(a)** Check that induced maps on classes are well defined and respect composition.
- **(b)** Prove homotopic maps induce the same maps on homology by evaluating on cycles.
- **(c)** For a short exact sequence of complexes, lift a cycle to the middle complex and take its differential to define a connecting map. Check independence under different lifts and under adding a boundary.
- **(d)** Prove exactness at the three kinds of terms in the resulting long exact sequence.

**Background: projective and injective modules.** A module $P$ is projective if maps out of $P$ lift through surjections. A projective resolution $P_\bullet\to M$ is an exact augmented complex with all $P_n$ projective and $n\ge0$. A module is injective if maps into it extend along injections; this is the dual notion, used in 10.8.

**Bridge: the first two lifts.** For a map $M\to N$, lift $P_0\to M\to N$ to $Q_0$. To extend to degree one, compose $P_1\to P_0\to Q_0$ and check that this lands in $\ker(Q_0\to N)$. Identify the surjection onto this kernel furnished by exactness of $Q$, then say exactly which projectivity assumption supplies the next lift. Now repeat the same reasoning with the difference of two degree-zero lifts to get the first homotopy map $P_0\to Q_1$.

<a id="problem-10-2"></a>

**Problem 10.2 [Core: resolutions exist and compare] ★★★**

- **(a)** Recall [extension on free generators](#prep-free). Show free modules are projective, then build a free resolution by taking free modules surjecting onto successive kernels.
- **(b)** Lift a map of augmented modules to a chain map between projective resolutions degree by degree.
- **(c)** For two lifts, construct a homotopy inductively: subtract the part of $dh+hd$ already built and lift the remaining map into the cycles.
- **(d)** Prove any two resolutions are chain homotopy equivalent over the identity of the resolved module.

**Definitions: Tor and Ext.** For commutative $R$, define $\operatorname{Tor}_n^R(M,N)=H_n(P_\bullet\otimes_R N)$. Over any ring define $\operatorname{Ext}^n_R(M,N)=H^n(\operatorname{Hom}_R(P_\bullet,N))$, where the degree-$n$ differential is precomposition by $d_{n+1}$ and cohomology is kernel modulo image in degree $n$.

<a id="problem-10-3"></a>

**Problem 10.3 [Core: derived functors are well defined] ★★**

- **(a)** Apply tensor and Hom to the homotopy from Problem 10.2 (for Hom, reverse the direction) and prove resolution independence and functoriality.
- **(b)** Compute $\operatorname{Tor}_0$ by right exactness of tensor, and $\operatorname{Ext}^0$ by applying the left exact functor $\operatorname{Hom}_R(-,N)$ to the presentation $P_1\to P_0\to M\to0$.
- **(c)** For fixed $M$, explain why a short exact sequence in the second variable gives a termwise short exact sequence after applying $\operatorname{Hom}_R(P_i,-)$, hence why $\operatorname{Ext}^n_R(M,-)$ has a long exact sequence. For Tor over a commutative ring, choose a free resolution to obtain the analogous long exact sequence in the second input.

<a id="problem-10-4"></a>

**Problem 10.4 [Transfer: the first two calculations] ★★**

- **(a)** Reuse $\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2$. Compute $\operatorname{Tor}_1^{\mathbb Z}(\mathbb Z/2,\mathbb Z/2)$ and $\operatorname{Ext}^1_{\mathbb Z}(\mathbb Z/2,\mathbb Z)$. Write the complexes and compute all positive degrees.
- **(b)** Identify the connecting maps that detect the failures in Problem 6.3(d), using the long exact sequences in the second input.
- **(c)** Generalize to $\operatorname{Tor}_1^{\mathbb Z}(\mathbb Z/m,N)$ and $\operatorname{Ext}^1_{\mathbb Z}(\mathbb Z/m,N)$ for $m\ge1$.

**Bridge: read an extension from one relation.** In an extension of $\mathbb Z/m$ by $N$, choose $x\in E$ lifting $1$. Then $mx\in N$. Replacing $x$ by $x+n$ changes $mx$ by $mn$, so the class in $N/mN$ is independent of the choice. It vanishes exactly when one can choose a lift killed by $m$, which gives a section. The next problem replaces the one relation $m\cdot1=0$ by the entire kernel of a projective presentation.

<a id="problem-10-5"></a>

**Problem 10.5 [Core: extensions] ★★★**

An extension of $M$ by $N$ is $0\to N\to E\to M\to0$; equivalence means a map of sequences that is the identity at the ends. Fix $0\to K\to P_0\to M\to0$ with $P_0$ projective.

- **(a)** Lift $P_0\to M$ to $P_0\to E$. Restrict to $K$ to get $K\to N$. Show changing the lift changes this by a map extending to $P_0$.
- **(b)** Conversely push out $K\to P_0$ along a map $K\to N$ using an explicit quotient of $N\oplus P_0$.
- **(c)** Show these constructions classify extensions by $\operatorname{coker}(\operatorname{Hom}(P_0,N)\to\operatorname{Hom}(K,N))$. Identify this quotient with $\operatorname{Ext}^1_R(M,N)$ and show zero means split.
- **(d)** Define addition of extensions by pulling the direct sum back along the diagonal of $M$ and pushing out along addition of $N$; check agreement with the quotient.

<a id="problem-10-6"></a>

**Problem 10.6 [Transfer: ordinary and modular characteristic] ★★**

- **(a)** If $G$ is finite and $|G|$ is invertible in $k$, show every $k[G]$-module is projective by Maschke's splitting argument (6.4). Deduce vanishing of all positive Ext groups in this case.
- **(b)** Compare with the projectivity of a free module over an arbitrary group algebra; explain why the trivial representation need not be free even in the semisimple case.

<a id="problem-10-7"></a>

**Problem 10.7 [Transfer: a periodic resolution] ★★★**

Over a field of characteristic $p$, identify $k[C_p]\cong k[t]/(t^p)$ by $t=g-1$.

- **(a)** Build a resolution of the trivial module alternating multiplication by $t$ and $t^{p-1}$, starting with $d_1=t$. Check exactness by computing kernels and images in the monomial basis.
- **(b)** Apply $\operatorname{Hom}_{k[C_p]}(-,k)$ and compute $\operatorname{Ext}^n(k,k)$.
- **(c)** Exhibit $k[t]/(t^2)$ as a nonsplit extension and identify its class up to a nonzero scalar. For $p=2$, match it with Problem 6.5. For $p>2$, explain why the two-dimensional extension is not the whole regular representation.

<a id="prep-injective"></a>

**Prerequisite problem: enough injectives and dimension shifting (Challenge ★★★).**

- **(a)** *(Baer's criterion.)* Prove $E$ is injective if every map $I\to E$ from a left ideal of $R$ extends to $R$. Given $A\subseteq B$ and $A\to E$, use Zorn's lemma to find a maximal extension to some $A'\subseteq B$, and if $A'\ne B$ extend further across one more element using the criterion.
- **(b)** Deduce that an abelian group is injective iff it is divisible. Conclude $\mathbb Q/\mathbb Z$ is injective, and that for $x\ne0$ in an abelian group there is a map to $\mathbb Q/\mathbb Z$ not killing $x$.
- **(c)** Show $\operatorname{Hom}_{\mathbb Z}(R,-)$ is right adjoint to the exact restriction functor from $R$-modules to abelian groups (this is coinduction, 5.3), so it sends injective groups to injective modules. Embed any module $M$ into $\prod\operatorname{Hom}_{\mathbb Z}(R,\mathbb Q/\mathbb Z)$, one factor for each group map $M\to\mathbb Q/\mathbb Z$. Conclude every module embeds in an injective one.
- **(d)** *(Dimension shifting.)* Let $(F^n)$ and $(G^n)$ be cohomological functors on $R$-modules (each with long exact sequences, naturally), with $F^0\cong G^0$, and both vanishing in positive degrees on injective modules. Using $0\to V\to E\to E/V\to0$ with $E$ injective, show $F^1(V)\cong\operatorname{coker}(F^0E\to F^0(E/V))$ and $F^{n+1}(V)\cong F^n(E/V)$ for $n\ge1$. Prove $F^n\cong G^n$ for all $n$ by induction, checking that the isomorphisms do not depend on the choice of $E$.

<a id="problem-10-8"></a>

**Problem 10.8 [Transfer: group cohomology in low degrees] ★★★**

Define $H^n(G,V)=\operatorname{Ext}^n_{k[G]}(k,V)$.

- **(a)** Prove $H^0(G,V)=V^G$.
- **(b)** Build $k[G]$-modules $P_n=k[G^{n+1}]$ with diagonal action, and show they are free, with basis the tuples $(1,g_1,\ldots,g_n)$. Take the differential to be the alternating sum of deleting entries, with augmentation in degree zero. Show $d^2=0$ and prove exactness by inserting $1$ at the front as a contracting homotopy of the underlying vector-space complex.
- **(c)** Prove $H^1$ consists of functions $c:G\to V$ with $c(gh)=c(g)+g c(h)$ modulo those of the form $c(g)=gv-v$.
- **(d)** Explain why this construction computes the right-derived functors of invariants: it is a cohomological functor in $V$ with degree zero invariants, and vanishes in positive degrees on injective $V$ by exactness of $\operatorname{Hom}(-,V)$. Use the [dimension-shifting prerequisite](#prep-injective).
- **(e)** *(The bar resolution is a nerve.)* Let $EG$ be the category with object set $G$ and exactly one arrow between any two objects. Identify the $n$-simplices of its nerve (Chapter 9 exit) with $G^{n+1}$, the face maps with deleting an entry, and $P_n$ with their linearization. Read the contracting homotopy of (b) as the statement that $1$ is an initial object of $EG$. Show that $G$ acts freely on the nerve of $EG$ by left multiplication, with quotient the nerve of $BG$: the quotient map sends $(g_0,\ldots,g_n)$ to the string $(g_1^{-1}g_0,\ldots,g_n^{-1}g_{n-1})$ of composable arrows of $BG$ (check that sending the arrow $g_{i-1}\to g_i$ of $EG$ to $g_i^{-1}g_{i-1}$ is a functor $EG\to BG$, whereas the bar coordinates $g_{i-1}^{-1}g_i$ give a functor to $BG^{op}\cong BG$). Deduce that $\operatorname{Hom}_{k[G]}(P_n,k)$ is the space of $k$-valued functions on the $n$-simplices of the nerve of $BG$. Thus $H^n(G,k)$ is the cohomology of a simplicial set. Its geometric realization (11.8) is the classifying space studied in *Topology Through Problems, Volume II*.

<a id="problem-10-9"></a>

**Problem 10.9 [Two proofs: extensions of the trivial representation] ★★**

Theorem: equivalence classes of extensions $0\to V\to E\to k\to0$ of $k[G]$-modules (trivial action on $k$) correspond bijectively to $H^1(G,V)$, with split extensions corresponding to $0$.

- **(a) Traditional.** Choose $e\in E$ mapping to $1$. Show $c(g)=ge-e$ lies in $V$ and satisfies the cocycle identity, that changing $e$ changes $c$ by a coboundary, and that equivalent extensions give the same class. Conversely, from a cocycle $c$ build $E=V\oplus k$ with $g(v,\lambda)=(gv+\lambda c(g),\lambda)$. Check that the two constructions are inverse.
- **(b) Categorical.** Deduce the theorem from 10.5 and 10.8 with no further computation.
- **(c) Compare.** Write the action of $g$ on $E$ in (a) as a block upper-triangular matrix. For $G=C_2$ acting on $k[C_2]$ in characteristic 2, find $e$ and $c$. Which proof makes the group structure on extensions (Baer sum) visible? Which one tells you that $H^1$ is independent of choices of resolution?

**Exit.** Use $H^1(C_p,k)$ and the periodic calculation to recover the same one-dimensional space in two ways. What does the additive homomorphism $C_p\to k$ say about the upper-triangular action on the associated extension?


<a id="chapter-11"></a>

# Chapter 11. Kan extensions

## Core proof path

Follow these problems in order. Read the definitions and local prerequisites at the linked problem; the other examples can be read alongside the path or on a second pass.
- **[11.1](#problem-11-1), [11.2](#problem-11-2)**: Identify Kan extensions as adjoints of restriction and prove the pointwise formulas, including the fully faithful case.
- **[11.3](#problem-11-3), [11.4](#problem-11-4)**: Compare ordinary induction and coinduction with their pointwise constructions and distinguish different indexing shapes.
- **[11.6](#problem-11-6), [11.7](#problem-11-7)**: Prove Yoneda density and recover a right adjoint as a specific pointwise left Kan extension. The coend formula in 11.5 is an optional second construction.
- **[11.8](#problem-11-8)** *(optional)*: Build geometric realization as a left Kan extension along Yoneda and prove it is left adjoint to the singular-simplices functor.

**Definitions.** For $J:A\to B$ and $F:A\to C$, a left Kan extension is $L:B\to C$ with $\eta:F\Rightarrow LJ$ such that composition with $\eta$ induces a bijection $\operatorname{Nat}(L,K)\cong\operatorname{Nat}(F,KJ)$ for all $K:B\to C$. A right Kan extension is dual and has $RJ\Rightarrow F$. A left Kan extension is pointwise if at each $b$ the cocone $Fa\to Lb$ induced by $\eta$ on $(J\downarrow b)$ is colimiting. The dual uses $(b\downarrow J)$ and limits. A functor $J:A\to B$ is dense if the functor $b\mapsto B(J-,b)$ is fully faithful.

<a id="problem-11-1"></a>

**Problem 11.1 [Core: restriction has adjoints when extensions exist] ★★**

- **(a)** Given all left Kan extensions along $J$, construct the functor $F\mapsto\operatorname{Lan}_J F$ on natural transformations using uniqueness. Prove it is left adjoint to precomposition.
- **(b)** Dualize.
- **(c)** For $B$ terminal recover colimits and limits, and determine the unit or counit in each case.

**Bridge: a worked extension with forced and unforced data.** Include the discrete pair $a,b$ into the category $a\to c\leftarrow b$. Fix $F(a)=A$, $F(b)=B$ in Set. The choice $L(c)=A\sqcup B$ with its two injections forces a unique map $L(c)\to K(c)$ once maps $A\to K(a)$ and $B\to K(b)$ are given. By contrast the right extension at $c$ is a singleton: there are no arrows from $c$ to $a$ or $b$. In the general formula the comma categories record exactly which legs are forced and which relations between them must hold.

<a id="problem-11-2"></a>

**Problem 11.2 [Core: the pointwise formula] ★★★**

Assume the relevant colimits in $C$ exist. Put $Lb=\operatorname{colim}_{(Ja\xrightarrow{u}b)}Fa$.

- **(a)** Given $b\to b'$, postcompose $u$ and use the colimit property to construct $Lb\to Lb'$. Obtain $\eta_a$ from $(a,1_{Ja})$.
- **(b)** Given $\theta:F\Rightarrow KJ$, use the legs $K(u)\theta_a$ to obtain $L\Rightarrow K$. Check naturality and uniqueness. Dualize the whole construction.
- **(c)** For fully faithful $J$, identify a terminal object in $(J\downarrow Ja)$ and an initial object in $(Ja\downarrow J)$, and show the respective unit and counit are invertible.

<a id="problem-11-3"></a>

**Problem 11.3 [Transfer: induction and coinduction without scalars] ★★★**

Let $J:BH\to BG$ be the inclusion.

- **(a)** Show that $(J\downarrow *)$ has objects $g\in G$ and arrows labeled $h$ from $g$ to $g'$ satisfying $g=g'h$. The diagram attaches $V$ at each object and acts by $h$. Write the colimit as the direct sum of copies of $V$ modulo $[gh,v]=[g,hv]$.
- **(b)** Recover the left $G$-action from postcomposition. Construct the natural comparison to $k[G]\otimes_{k[H]}V$.
- **(c)** On the right, write $( *\downarrow J)$ and show its limit consists of functions $f:G\to V$ with $f(hg)=hf(g)$, with action $(s f)(g)=f(gs)$. Match this with the Hom of Problem 5.4.
- **(d)** Check directly or by matching universal arrows that the comparisons preserve reciprocity.

<a id="problem-11-4"></a>

**Problem 11.4 [Transfer: boundary data] ★★**

Assume the target category has finite products, finite coproducts, an initial object, and a terminal object.

- **(a)** Include the two-element discrete category $A=\{a,b\}$ in the cospan-shaped poset $B$ with $a\le c$ and $b\le c$. Compute both Kan extensions at $c$, and check their restriction to $a,b$ by using full faithfulness.
- **(b)** Reverse the new arrows, so a bottom element $d$ maps to $a,b$. Compute the left and right extensions at $d$ and identify the comparison maps as the unique legs from an initial object or projections from a product.
- **(c)** Include the discrete pair into the chain $a<c<b$. Compute the two extensions at $c$ and show that the first depends on $F(a)$ and the second on $F(b)$, not on both.
- **(d)** In (c), compute both extensions at $a$ and at $b$ as well. Explain which of them fail to restrict to $F$ and why the full-faithfulness argument of 11.2(c) does not apply.
- **(e)** Identify precisely why an empty comma category contributes an initial or terminal object rather than no value.

<a id="problem-11-5"></a>

**Problem 11.5 [Extension: coend formula] ★★★**

In a category $C$ with the required coproducts and coequalizers, write $S\cdot X$ for the coproduct of $S$ copies of $X$.

- **(a)** Prove $\int^a B(Ja,b)\cdot Fa\cong(\operatorname{Lan}_J F)(b)$ by showing maps out of the coend are exactly cocones on $(J\downarrow b)$. Identify separately the generating legs and the relations.
- **(b)** Check the formula recovers 11.3 in vector spaces.

<a id="problem-11-6"></a>

**Problem 11.6 [Core: density] ★★★**

For small $A$, let $y:A\to\widehat A$ be Yoneda.

- **(a)** Show that $(y\downarrow P)$ is the category of elements of $P$ by Problem 3.5.
- **(b)** Express $P$ as the colimit of representables indexed by that category: evaluate the claimed colimit at $x$ and use the relation between a triple $(a,p,f:x\to a)$ and $(x,P(f)p,1_x)$.
- **(c)** Show that $y$ is dense (apply Yoneda to $\widehat A(y-,P)$), and deduce from (b) that the pointwise left Kan extension of $y$ along itself is the identity on presheaves.

<a id="problem-11-7"></a>

**Problem 11.7 [Core: recover an adjoint as a Kan extension] ★★★**

Let $L:\mathcal A\to\mathcal B$ have a right adjoint $R$ with counit $\varepsilon$.

- **(a)** Prove that $(Rb,\varepsilon_b:LRb\to b)$ is terminal in $(L\downarrow b)$: translate the defining triangle of a map into the hom-set bijection.
- **(b)** Deduce from 11.2 that $R$ is a pointwise left Kan extension of $1_{\mathcal A}$ along $L$, with structure transformation the original unit. Check that the constructed arrows agree with $R$ on maps by naturality of the counit.
- **(c)** Dualize. For $\Delta$ in 4.10 this gives a different viewpoint from taking a Kan extension along the functor to the terminal category: specify exactly which functor is being extended in each description.

<a id="problem-11-8"></a>

**Problem 11.8 [Extension: geometric realization and singular sets] ★★★**

Let $\Delta$ be the category of the Chapter 9 exit (finite ordinals $[n]$ and monotone maps). A **simplicial set** is a presheaf on $\Delta$. Let $\Delta^\bullet:\Delta\to\mathbf{Top}$ send $[n]$ to the standard simplex $\Delta^n$ of 12F, and a monotone $\theta$ to the affine map that sends vertex $i$ to vertex $\theta(i)$. Write $y:\Delta\to\widehat\Delta$ for Yoneda.

- **(a)** For a space $X$, show that $\operatorname{Sing}X:[n]\mapsto\mathbf{Top}(\Delta^n,X)$ is a simplicial set, functorial in $X$.
- **(b)** For a simplicial set $S$, define its **geometric realization** $|S|$ as the colimit of $\Delta^\bullet$ over the category of elements of $S$ ([11.6](#problem-11-6)); it exists because $\mathbf{Top}$ has small colimits (4.2, 4.3). Prove $\mathbf{Top}(|S|,X)\cong\widehat\Delta(S,\operatorname{Sing}X)$ naturally in $S$ and $X$: a cocone is a family of maps $\Delta^n\to X$, one for each simplex, compatible with every monotone $\theta:[m]\to[n]$ (in particular with faces and degeneracies), and that is exactly a natural transformation $S\Rightarrow\operatorname{Sing}X$. Conclude $|-|\dashv\operatorname{Sing}$.
- **(c)** Show $|y[n]|\cong\Delta^n$, using a terminal object of the category of elements of a representable. Explain why $|-|$ is the pointwise left Kan extension of $\Delta^\bullet$ along $y$ (11.2), and compare with the Exit of this chapter.
- **(d)** Show that the singular chain complex of 12F is obtained from $\operatorname{Sing}X$ by linearizing and taking the alternating sum of faces. Show also that the nerve of a small category (Chapter 9 exit) is a simplicial set, so that every small category, for example $BG$ in 10.8(e), has a geometric realization.

**Exit.** In a category with the necessary colimits, show that a functor on $A$ extends to the presheaf category by taking the colimits in Problem 11.6. State which additional preservation assumption forces a competing extension to agree with this one.

<a id="chapter-12"></a>

# Chapter 12. Capstones

## Core proof paths for the capstones

These are independent projects, not a single required sequence. Choose one and use its local prerequisites.
- **[12.1](#problem-12-1), [12.2](#problem-12-2), [12.3](#problem-12-3)**: Use reciprocity, splitting, and Ext to compare ordinary and modular permutation representations.
- **[12.4](#problem-12-4), [12.5](#problem-12-5), [12.6](#problem-12-6)**: Prove the fundamental-groupoid pushout by subdividing paths and homotopies, then extract a based presentation.
- **[12.7](#problem-12-7), [12.8](#problem-12-8), [12.9](#problem-12-9), [12.10](#problem-12-10), [12.11](#problem-12-11)**: Use limits, stalks, and localization to prove gluing tests and compute a scheme fiber.
- **[12.12](#problem-12-12), [12.13](#problem-12-13), [12.14](#problem-12-14), [12.15](#problem-12-15)**: Build the ultrafilter monad, prove its algebra category recovers compact Hausdorff spaces, and construct the Stone–Čech compactification twice.
- **[12.16](#problem-12-16), [12.17](#problem-12-17)**: Construct singular chains and prove the degree-zero homology calculation.
- **[12.18](#problem-12-18), [12.19](#problem-12-19), [12.20](#problem-12-20), [12.21](#problem-12-21)**: Prove finite Stone duality and Pontryagin duality for finite abelian groups, and read the Fourier transform as a duality.
- **[12.22](#problem-12-22), [12.23](#problem-12-23), [12.24](#problem-12-24), [12.25](#problem-12-25)**: Make the fiber of a covering into a functor, compute $\pi_1(S^1)$ twice, classify coverings by $\pi_1$-sets, and find the Galois correspondence again.
- **[12.26](#problem-12-26), [12.27](#problem-12-27), [12.28](#problem-12-28), [12.29](#problem-12-29), [12.30](#problem-12-30), [12.31](#problem-12-31)**: Treat smooth manifolds as local data at the level of rigor of Warner's *Foundations*: recover points and maps from function algebras, make the chain rule into functoriality, identify vector bundles with projective modules, and compute de Rham cohomology two ways.

<a id="section-12a"></a>

## 12A. Representations: three ways to induce

**Prerequisites:** Chapters 5, 6, 8, 10, and 11. Let $G=S_3$ and $H$ the stabilizer of one letter, so $H\cong C_2$. Work first over $\mathbb C$, then over a field of characteristic $3$.

<a id="problem-12-1"></a>

**Problem 12.1 [Cosets and colimits] ★★**

- **(a)** Compute $\operatorname{Ind}_H^G k$ on the three cosets. Give the matrices of a transposition and a 3-cycle in the coset basis.
- **(b)** Repeat using the generators and relations of the Kan extension (the colimit description of 11.3(a)).
- **(c)** Construct the comparison using its values on the generators, and show it preserves the unit of induction–restriction (as in 11.3(b),(d)).

<a id="problem-12-2"></a>

**Problem 12.2 [Ordinary characteristic] ★★★**

Over $\mathbb C$:

- **(a)** Split the permutation representation as the constant line and the augmentation kernel. Prove the kernel irreducible: a $G$-stable line must be an eigenline of a 3-cycle, but a transposition exchanges its two nontrivial eigenspaces.
- **(b)** Compute the character of the kernel at the three conjugacy classes.
- **(c)** Show its equivariant endomorphisms are scalars: an endomorphism has an eigenvalue over $\mathbb C$ and its eigenspace is invariant.
- **(d)** Deduce that the space of maps from the permutation representation to the kernel has dimension one, and use reciprocity to deduce that the kernel has a one-dimensional space of $H$-invariants. Compare with a direct matrix calculation.
- **(e)** Check that endomorphisms of the permutation module form a two-dimensional vector space by computing $H$-orbits in $G/H$.

<a id="problem-12-3"></a>

**Problem 12.3 [Modular characteristic] ★★★**

In characteristic $3$:

- **(a)** Prove that the constant line is contained in the augmentation kernel and that $0\to\ker\epsilon\to k[G/H]\xrightarrow{\epsilon}k\to0$ cannot split.
- **(b)** Restrict to a cyclic subgroup of order $3$ and identify the middle term with its regular module. Use powers of $t=g-1$ to exhibit the filtration and find a two-dimensional nonsplit subquotient. Match that subquotient with the extension class in Problem 10.7.
- **(c)** Explain why the induction functor remains exact despite the failure of this particular sequence to split.

<a id="section-12b"></a>

## 12B. Fundamental groupoids and gluing

**Prerequisites:** Problems 2.8 and 4.1–4.3, the [metric-space prerequisite](#prep-metric) (for Lebesgue numbers), the product topology ([product prerequisite](#prep-product) and 4.2), and the definition of $\pi_1(X,x)$ in the [homotopy-groups prerequisite](#prep-homotopy) before 8.7 (for 12.6). A space is compact if every open cover has a finite subcover. A Lebesgue number for an open cover of a metric space is a positive $\delta$ such that every subset of diameter less than $\delta$ lies in some member of the cover.

<a id="prep-compact"></a>

**Prerequisite problem: compactness of the square and Lebesgue numbers ★★.**

- **(a)** *(Heine–Borel for the interval.)* Given an open cover of $[0,1]$, let $s$ be the supremum of the $t$ for which $[0,t]$ is covered by finitely many members. Using the least-upper-bound property, show $s=1$ and that $[0,1]$ itself is finitely covered.
- **(b)** *(Tube lemma.)* If $X$ and $Y$ are compact, prove $X\times Y$ is compact: for fixed $x$, cover $\{x\}\times Y$ by finitely many basic opens and intersect their first factors to get a tube $W_x\times Y$; then cover $X$ by finitely many $W_x$. Deduce $[0,1]^2$ is compact.
- **(c)** Show continuous images of compact spaces are compact, and closed subsets of compact spaces are compact.
- **(d)** *(Lebesgue number lemma.)* For an open cover of a compact metric space, take a finite subcover $U_1,\ldots,U_n$ and set $f(x)=\max_id(x,X\setminus U_i)$ (with $d(x,\varnothing)=1$). Show $f$ is continuous and positive. By (c), $f(X)$ is a compact subset of $(0,\infty)$; covering it by the sets $(1/n,\infty)$ gives a positive lower bound $\delta$. Show that $\delta$ is a Lebesgue number.

Apply (d) to the pullback of an open cover along a path $[0,1]\to X$ or a homotopy $[0,1]^2\to X$.

<a id="problem-12-4"></a>

**Problem 12.4 [Divide paths] ★★★**

Suppose $X=U\cup V$ with $U,V$ open. Suppose given functors from $\Pi_1(U)$ and $\Pi_1(V)$ to a category $D$ agreeing on $\Pi_1(U\cap V)$.

- **(a)** Define their common extension to objects of $\Pi_1(X)$.
- **(b)** Subdivide a path into pieces lying in $U$ or $V$. Define its image by composing the images of the pieces.
- **(c)** Prove that subdividing further does not change the result. Compare any two subdivisions by a common refinement and justify every change of label from $U$ to $V$.

<a id="problem-12-5"></a>

**Problem 12.5 [Divide homotopies] ★★★**

- **(a)** For an endpoint-fixed homotopy square, subdivide into a sufficiently fine grid so the image of each small rectangle lies in one member of the cover. Use endpoint-fixed homotopy inside each image-containing open set to equate the composites along its two monotone boundary routes.
- **(b)** Show internal edges cancel or give equal intermediate composites. The vertical sides of the square are constant paths, so their images are identities; conclude the two original paths have the same image.
- **(c)** Check composition and uniqueness. Conclude that the square of **fundamental groupoids on all points** of $U\cap V,U,V,X$ is a pushout. No claim is made that the inclusion-induced functors are full or faithful.

<a id="problem-12-6"></a>

**Problem 12.6 [A based payoff] ★★★**

Suppose $U,V,U\cap V$ are path connected and $x\in U\cap V$.

- **(a)** Choose paths from $x$ to each point of the intersection inside it, taking the constant path at $x$ itself, then choose such paths to the remaining points inside the appropriate open. Use these choices to turn each local path into a loop at $x$.
- **(b)** Prove that $\pi_1(X,x)$ is the pushout of $\pi_1(U,x)\leftarrow\pi_1(U\cap V,x)\to\pi_1(V,x)$ in groups (the *free product with amalgamation*). For existence, extend arbitrary compatible homomorphisms to functors into a one-object groupoid. For uniqueness, subdivide a loop at $x$ and insert the chosen paths to show that $\pi_1(X,x)$ is generated by the images of the two local loop groups.
- **(c)** Apply this to $S^2$ covered by the complements of the two poles ($S^2$ minus a pole is homeomorphic to $\mathbb R^2$ by stereographic projection, so it is simply connected by straight-line homotopies; check that $U\cap V$ is path connected). Explain why the same based argument does not apply directly to the circle covered by two punctured circles (Problem 12.23 handles this case). The [several-base-point version](#prep-vk-basepoints) in 12H generalizes (a)–(b).

<a id="section-12c"></a>

## 12C. Sheaves from local data

**Prerequisites:** Chapters 3, 4, and 9. The germ of a section at a point is its class in the stalk from 9.4. A presheaf $F$ is a sheaf if for every open cover $U=\bigcup U_i$, a family $s_i\in F(U_i)$ agreeing on overlaps has a unique glued section in $F(U)$. The empty cover requires $F(\varnothing)$ to have one element.

<a id="problem-12-7"></a>

**Problem 12.7 [Gluing as an equalizer] ★★**

- **(a)** Express the sheaf condition as an equalizer of the two maps $\prod_i F(U_i)\rightrightarrows\prod_{i,j}F(U_i\cap U_j)$.
- **(b)** Prove that continuous real-valued functions form a sheaf.
- **(c)** With a set $S$ of at least two elements, show the presheaf with value $S$ on every nonempty open, identity restrictions between nonempty opens, and a singleton on the empty open is not a sheaf on a two-point discrete space.
- **(d)** Compare it with the sheaf of locally constant $S$-valued functions and show the canonical map induces an isomorphism on stalks.

<a id="problem-12-8"></a>

**Problem 12.8 [Stalkwise tests] ★★★**

- **(a)** Prove that two sections of a sheaf are equal if their germs agree at every point.
- **(b)** If a map of sheaves is bijective on stalks, lift each germ of a target section locally, shrink until its image agrees with the target section, then use stalkwise injectivity to make the local lifts agree on overlaps. Glue and deduce the map is an isomorphism.
- **(c)** Apply the test to the map of 12.7(d) and locate exactly which gluing step fails for its source.

<a id="section-12d"></a>

## 12D. Affine geometry: tensor becomes a fiber product

**Prerequisites:** Chapters 3–5 and Problem 9.4. An ideal $\mathfrak p$ of a commutative ring is prime if it is proper and $ab\in\mathfrak p$ implies $a\in\mathfrak p$ or $b\in\mathfrak p$. The localization $A_{\mathfrak p}$ inverts all elements outside $\mathfrak p$. A ring is local if it has a unique maximal ideal; a homomorphism of local rings is local if the inverse image of the target maximal ideal is the source maximal ideal. For a commutative ring $A$, $\operatorname{Spec}A$ is its set of prime ideals with basic opens $D(f)=\{\mathfrak p:f\notin\mathfrak p\}$; check that $D(f)\cap D(g)=D(fg)$, so these sets form a basis of a topology. The affine scheme is this space with its structure sheaf, with sections $A_f$ on $D(f)$ and the localization restrictions $A_g\to A_f$ for $D(f)\subseteq D(g)$. The prerequisite problem below proves that these restrictions exist and the sheaf property that makes this work. A *locally ringed space* is a space with a sheaf of commutative rings whose stalks are local rings; a morphism $X\to Y$ is a continuous map $f$ with ring maps $\mathcal O_Y(V)\to\mathcal O_X(f^{-1}V)$, compatible with restriction, whose induced stalk maps are local. A *scheme* is a locally ringed space covered by open sets isomorphic to affine schemes. Two further facts are **Theorems (cited)** (Vakil, *The Rising Sea*, Ch. 2, 4 and 6): data given on the basic opens and satisfying the sheaf property extend uniquely to a sheaf on $\operatorname{Spec}A$ (its stalks are computed in 12.9(b)); and morphisms from a locally ringed space $T$ to $\operatorname{Spec}A$ correspond to ring maps $A\to\mathcal O_T(T)$. In particular maps of affine schemes correspond contravariantly to ring maps.

<a id="prep-structure-sheaf"></a>

**Prerequisite problem: the sheaf property on basic opens (Challenge ★★★).**

- **(a)** Prove that the basic opens $D(f_i)$ cover $\operatorname{Spec}A$ iff the $f_i$ generate the unit ideal. For the forward direction, a proper ideal lies in a maximal ideal (Zorn's lemma, as in the [Nullstellensatz prerequisite](#prep-nullstellensatz)), and maximal ideals are prime.
- **(b)** Deduce that $\operatorname{Spec}A$ is compact.
- **(c)** For a cover by $D(f_1),\ldots,D(f_n)$, prove that $A\to\prod_iA_{f_i}\rightrightarrows\prod_{i,j}A_{f_if_j}$ is an equalizer. For injectivity, if $a/1=0$ in every $A_{f_i}$, then $f_i^Na=0$ for all $i$, and the $f_i^N$ still generate the unit ideal. For gluing, write compatible elements as $a_i/f_i^N$ with a common $N$, use compatibility to get $(f_if_j)^M(a_if_j^N-a_jf_i^N)=0$, and set $a=\sum_jb_ja_jf_j^M$ where $1=\sum_jb_jf_j^{N+M}$.
- **(d)** Show that the primes of $A_g$ correspond to the primes of $A$ not containing $g$ (contract and extend), so that $D(g)\cong\operatorname{Spec}A_g$. Show that if $D(f)\subseteq D(g)$ then $g/1$ is a unit in $A_f$: otherwise it lies in a maximal ideal of $A_f$, whose contraction is a prime of $A$ containing $g$ but not $f$. Deduce that $A_f$ depends only on the open set $D(f)$, up to unique isomorphism, and that restrictions $A_g\to A_f$ exist and compose. Then repeat (c) with $A$ replaced by $A_g$, to cover $D(g)$ by finitely many basic opens.
- **(e)** Deduce the sheaf property for an arbitrary cover of $D(g)$ by basic opens: use (b), applied to $A_g$, to pass to a finite subcover, and check agreement with each remaining member $D(f_k)$ by applying the injectivity in (c) to the cover of $D(f_k)$ by the sets $D(f_kf_i)$.

<a id="problem-12-9"></a>

**Problem 12.9 [Localization and restrictions] ★★**

- **(a)** Recall the [extension rule for localization](#prep-localization). Prove $D(f)\cap D(g)=D(fg)$ and that inverse images under contraction of primes take basic opens to basic opens.
- **(b)** For $x=\mathfrak p$, compare the colimit of rings $A_f$ over basic neighborhoods of $x$ with $A_{\mathfrak p}$. Construct both maps by the universal property of localization and verify they are inverse.
- **(c)** Show that $A_{\mathfrak p}$ is local with maximal ideal $\mathfrak pA_{\mathfrak p}$: every element outside it is a unit. For a ring map $A\to B$, verify that the induced stalk maps are local.

<a id="problem-12-10"></a>

**Problem 12.10 [The affine fiber product] ★★★**

Let $A\to B$ and $A\to C$ be maps of commutative rings, making $B$ and $C$ into $A$-modules.

- **(a)** Define multiplication on $B\otimes_A C$ on pure tensors and check balancing.
- **(b)** Prove maps of commutative rings out of it correspond to pairs of maps out of $B$ and $C$ agreeing on $A$, with inverse formula $b\otimes c\mapsto u(b)v(c)$. Reverse arrows to compute the fiber product in affine schemes.
- **(c)** To obtain the same universal property against a general scheme, cover the test scheme by affine opens, apply the affine property locally, check agreement on overlaps by restricting to affine subopens, and use gluing of morphisms of locally ringed spaces (**Theorem (cited)**, Vakil, Ch. 6). Alternatively, use the cited form in the 12D introduction directly: morphisms $T\to\operatorname{Spec}(B\otimes_AC)$ are ring maps $B\otimes_AC\to\mathcal O_T(T)$, hence by (b) compatible pairs.

<a id="problem-12-11"></a>

**Problem 12.11 [A nonreduced fiber] ★★**

For a field $k$:

- **(a)** Compute the fiber over $t=0$ of $\operatorname{Spec} k[x]\to\operatorname{Spec} k[t]$ induced by $t\mapsto x^2$: the fiber product, via 12.10, with the point $\operatorname{Spec}k\to\operatorname{Spec}k[t]$ given by $t\mapsto0$. Identify its coordinate ring and its prime ideals.
- **(b)** Compare the fiber with the one obtained from the map $t\mapsto x$.
- **(c)** Explain why the set of points does not determine the affine scheme. (Problem 12.28(c) makes the extra "infinitesimal direction" precise.)

<a id="section-12e"></a>

## 12E. Convergence, the ultrafilter monad, and Stone–Čech

**Prerequisites:** Chapters 4, 5, and 7, and the definition of compactness in Section 12B (closure and Hausdorffness are defined in the [continuity prerequisite](#prep-top) of Chapter 1). A proper filter on $X$ is an upward-closed family of subsets containing $X$ but not the empty set, closed under finite intersections. An ultrafilter is maximal among proper filters. A filter converges to $x$ if it contains all neighborhoods of $x$.

<a id="prep-ultrafilter"></a>

**Prerequisite problem: the ultrafilter lemma ★★.** A family of subsets has the finite intersection property if each finite subfamily has nonempty intersection.

- **(a)** Show that a family with the finite intersection property generates a proper filter (the supersets of finite intersections).
- **(b)** Apply Zorn's lemma to proper filters containing it, ordered by inclusion, to obtain an ultrafilter containing the family.
- **(c)** Prove a proper filter $\mathcal U$ is an ultrafilter iff for every $A$ it contains $A$ or $X\setminus A$.

**Bridge: turn an open cover into a finite-intersection test.** A family of subsets has the finite intersection property if each finite subfamily has nonempty intersection. Take complements in the open-cover definition of compactness from Section 12B. Prove that compactness is equivalent to every family of closed sets with the finite intersection property having nonempty intersection. For a proper filter, its members have the finite intersection property. Show the closures of its members still have that property and that a point in all the closures has every neighborhood meeting every filter member. Explain what maximality of an ultrafilter lets you conclude from the last condition.

<a id="problem-12-12"></a>

**Problem 12.12 [Compactness and uniqueness] ★★**

- **(a)** Using part (c) of the [ultrafilter-lemma prerequisite](#prep-ultrafilter), note that an ultrafilter contains exactly one of $A$ and $X\setminus A$.
- **(b)** Show compactness is equivalent to every ultrafilter converging by applying the finite intersection property to closed sets.
- **(c)** Prove Hausdorffness is equivalent to every ultrafilter converging to at most one point. For the converse, use the two neighborhood systems of distinct points that cannot be separated.

<a id="problem-12-13"></a>

**Problem 12.13 [The monad] ★★★**

Let $\beta X$ be the set of ultrafilters, with $\beta f(\mathcal U)=\{B:f^{-1}B\in\mathcal U\}$. Define $\eta_X(x)$ as the principal ultrafilter and $\mu_X(\mathcal W)$ by $A\in\mu_X(\mathcal W)$ iff $\widehat A=\{\mathcal U:A\in\mathcal U\}$ lies in $\mathcal W$.

- **(a)** Check well-definedness, naturality and all monad laws by testing membership.
- **(b)** If $X$ is compact Hausdorff, prove its limit map $a:\beta X\to X$ obeys the algebra laws: if $a(\beta a(\mathcal W))=x$, show for each open neighborhood $U$ of $x$ that $a^{-1}(U)\subseteq\widehat U$ and hence $\mu_X(\mathcal W)$ converges to $x$.

<a id="problem-12-14"></a>

**Problem 12.14 [Recover the topology] ★★★**

For a $\beta$-algebra $(X,a)$, define $c(A)=a(\widehat A)$.

- **(a)** Prove extensivity, preservation of the empty set and finite unions.
- **(b)** If $c(A)\in\mathcal U$, choose for each $x\in c(A)$ a witness $\mathcal V_x\in\widehat A$ with $a(\mathcal V_x)=x$. Use the restriction of $\mathcal U$ to $c(A)$ and its pushforward along this choice to produce $\mathcal W$ with $\widehat A\in\mathcal W$ and $\beta a(\mathcal W)=\mathcal U$. Use the algebra law to prove $c(c(A))=c(A)$. Show the $c$-fixed sets are the closed sets of a topology with closure $c$.
- **(c)** Show $\mathcal U$ converges to $a(\mathcal U)$ since a closed member of $\mathcal U$ contains this point. If $\mathcal U$ also converges to $x$, then $x\in c(A)$ for all $A\in\mathcal U$. Extend the family consisting of all $\widehat A$ for $A\in\mathcal U$ together with $a^{-1}(\{x\})$ to an ultrafilter $\mathcal W$. Apply the algebra law to prove $x=a(\mathcal U)$. Conclude compact Hausdorffness.
- **(d)** In any compact Hausdorff space show $x\in\overline A$ iff an ultrafilter containing $A$ converges to $x$, and deduce the topology is recovered. Prove the morphisms are exactly continuous maps by testing preservation of ultrafilter limits.

You have now identified compact Hausdorff spaces with the algebra category of this monad.

<a id="prep-tychonoff"></a>

**Prerequisite problem: Tychonoff's theorem via ultrafilters ★★.** Using 12.12(b), prove that a product of compact spaces is compact. Given an ultrafilter $\mathcal U$ on $\prod X_i$, show each pushforward $\pi_{i*}\mathcal U$ is an ultrafilter on $X_i$, choose a limit $x_i$ of each, and prove $\mathcal U$ converges to $(x_i)$ by testing on basic opens, which constrain finitely many coordinates. Where did you use the axiom of choice?

<a id="prep-urysohn"></a>

**Prerequisite problem: Urysohn's lemma and the cube embedding (Challenge ★★★).**

- **(a)** Prove that in a compact Hausdorff space, disjoint closed sets have disjoint open neighborhoods: first separate a point from a closed set by compactness, then do it for two closed sets.
- **(b)** *(Urysohn's lemma.)* In a space with the property in (a), prove that disjoint closed $A,B$ admit a continuous $f:X\to[0,1]$ with $f=0$ on $A$ and $f=1$ on $B$. Build opens $U_r$ for dyadic rationals $r\in(0,1]$ with $A\subseteq U_r$, $\overline{U_r}\subseteq U_s$ for $r<s$, and $U_1=X\setminus B$, by repeatedly using (a) in the form "a closed set inside an open set has an open neighborhood whose closure stays inside". Set $f(x)=\inf\{r:x\in U_r\}$ (with $\inf\varnothing=1$) and check continuity.
- **(c)** Prove that a continuous bijection from a compact space to a Hausdorff space is a homeomorphism: compact subsets of Hausdorff spaces are closed.
- **(d)** For compact Hausdorff $K$, prove $K\to[0,1]^{C(K,[0,1])}$, $x\mapsto(f(x))_f$, is a homeomorphism onto a closed subspace.

<a id="problem-12-15"></a>

**Problem 12.15 [Two proofs: the Stone–Čech compactification of a set] ★★★**

Theorem: for every set $X$ there is a compact Hausdorff space $\beta X$ and a map $\eta:X\to\beta X$ such that every function $X\to K$ into a compact Hausdorff space extends uniquely to a continuous map $\beta X\to K$.

- **(a) Traditional.** Use [Tychonoff's theorem](#prep-tychonoff) and the [cube embedding](#prep-urysohn). Let $Q=[0,1]^{[0,1]^X}$ and let $\beta X$ be the closure of the image of $x\mapsto(f(x))_f$. Prove the extension property, first for $K=[0,1]$ using a projection, then for $K\subseteq[0,1]^S$ coordinatewise. Prove uniqueness by density.
- **(b) Categorical.** Give the set of ultrafilters the topology with basic opens $\widehat A$. Prove it is compact Hausdorff. Check that every ultrafilter $\mathcal W$ on $\beta X$ converges to $\mu_X(\mathcal W)$ in this topology, so $\mu_X$ is its limit map and $(\beta X,\mu_X)$ is the $\beta$-algebra of this compact Hausdorff space. Prove that $\eta$ has dense image, and that $(\beta X,\mu_X)$ is the *free* $\beta$-algebra on $X$ (Problem 7.3). Using 12.14, deduce the extension property: $\overline f(\mathcal U)=a_K(\beta f(\mathcal U))$, the limit in $K$ of the pushed-forward ultrafilter.
- **(c) Compare.** Which proof gives a concrete description of the points of $\beta X$? Which shows directly that $\beta$ is left adjoint to the forgetful functor $\mathbf{CHaus}\to\mathbf{Set}$? For a general space $X$, explain how 5.10 (with a cardinality bound as solution set) gives a reflection of $\mathbf{Top}$ onto $\mathbf{CHaus}$, and how (a) adapts using bounded continuous functions.

<a id="section-12f"></a>

## 12F. From spaces to chain complexes

**Prerequisites:** Problems 2.9 and 10.1; 12.16(c) and 12.17(b) compare with 10.8 and 4.6. This short continuation constructs singular homology and computes degree zero; it does not take higher homotopy invariance or excision as already proved. Those results (the prism operator, excision by subdivision, Mayer–Vietoris, the homology of spheres, Brouwer's theorem in every dimension, cellular homology, and universal coefficients) are developed in the companion *Topology Through Problems, Volume II*. Problem 11.8 explains the singular chains as the linearization of a right adjoint.

**Definitions.** The standard $n$-simplex $\Delta^n$ is the subset of $\mathbb R^{n+1}$ with nonnegative coordinates summing to $1$. Its $i$th face inclusion $\delta_i:\Delta^{n-1}\to\Delta^n$ inserts zero in slot $i$ (slots start at zero). A singular $n$-simplex of $X$ is a continuous map $\sigma:\Delta^n\to X$. Let $C_n(X)$ be the free abelian group on these maps, and let $C_n(X)=0$ in negative degrees.

<a id="problem-12-16"></a>

**Problem 12.16 [From composition to a differential] ★★**

- **(a)** Define $d_n[\sigma]=\sum_i(-1)^i[\sigma\delta_i]$ for $n\ge1$ and $d_0=0$. For each pair of distinct omitted slots in the original simplex, show that its codimension-two face occurs twice under two orders of omission, with opposite signs. Deduce $d^2=0$.
- **(b)** Construct the chain map of a continuous $f:X\to Y$ by postcomposition and deduce functoriality of $H_n(X)$.
- **(c)** Relate the cancellation here to the deletion differential of Problem 10.8; the common mechanism is a relation between face maps, not the existence of a group action.

<a id="problem-12-17"></a>

**Problem 12.17 [What degree zero remembers] ★★**

- **(a)** The endpoints of any path represent the same class in $H_0(X)$, because their difference is the boundary of a singular $1$-simplex. Map $C_0(X)$ to the free abelian group on path components by sending each point to its component generator. Prove the kernel is generated by differences of points in one path component.
- **(b)** Deduce $H_0(X)\cong\mathbb Z[\pi_0(X)]$ naturally, with $\pi_0$ the path components of 2.9. Compare this construction with coinvariants of a permutation representation in 4.6.
- **(c)** If two maps $X\to Y$ are homotopic, prove they induce the same map on $H_0$ by tracing each point along the homotopy (compare 2.9(b): $H_0$ factors through $h\mathbf{Top}$); explain why this argument by itself does not prove the higher-degree claim.

<a id="section-12g"></a>

## 12G. Dualities

**Prerequisites:** Chapters 2–5; 12.18(d) also uses the [ultrafilter-lemma prerequisite](#prep-ultrafilter) and compactness from 12B and 12E. The theme: a category is equivalent to the opposite of another, and the equivalence is given by maps into one special object.

<a id="prep-boolean"></a>

**Prerequisite problem: lattices and Boolean algebras ★.** A lattice is a poset with binary meets $\wedge$ and joins $\vee$; it is bounded with least element $0$ and greatest element $1$. A Boolean algebra is a bounded distributive lattice in which every $b$ has a complement $\neg b$ with $b\wedge\neg b=0$, $b\vee\neg b=1$. A homomorphism preserves $\wedge,\vee,0,1$. An atom is a minimal nonzero element.

- **(a)** Show complements are unique, and that homomorphisms preserve them.
- **(b)** Show $\mathcal P(X)$ is a Boolean algebra whose atoms are the singletons, and that inverse image along $f:X\to Y$ is a homomorphism $\mathcal P(Y)\to\mathcal P(X)$.
- **(c)** In a finite Boolean algebra, prove every nonzero element lies above an atom and that distinct atoms meet in $0$.

<a id="problem-12-18"></a>

**Problem 12.18 [Finite Stone duality] ★★★**

- **(a)** For a finite Boolean algebra $B$ with atom set $\operatorname{At}(B)$, prove $b\mapsto\{x\in\operatorname{At}(B):x\le b\}$ is an isomorphism $B\cong\mathcal P(\operatorname{At}B)$.
- **(b)** Prove that, for finite sets $X,Y$, homomorphisms $\mathcal P(Y)\to\mathcal P(X)$ correspond to functions $X\to Y$ via inverse image. Show the correspondence is representability: a homomorphism $\mathcal P(Y)\to\{0,1\}$ is the same as a point of $Y$. (For infinite $Y$ this fails: compare 12E and part (d).)
- **(c)** Conclude, using 2.6, that $\mathcal P$ is an equivalence $\mathbf{FinSet}^{op}\simeq\mathbf{FinBool}$.
- **(d)** *(Challenge ★★★: Stone's representation theorem.)* For an infinite Boolean algebra there may be no atoms; ultrafilters replace them. Call $u\subseteq B$ an ultrafilter if it is upward closed, closed under $\wedge$, omits $0$, and contains exactly one of $b,\neg b$ for each $b$. Let $S(B)$ be the set of ultrafilters with basic opens $U_b=\{u:b\in u\}$. Prove: $b\mapsto U_b$ is a homomorphism; it is injective (for $b\ne b'$, extend $\{b\wedge\neg b'\}$ or $\{b'\wedge\neg b\}$ to an ultrafilter by repeating the proof of the [ultrafilter lemma](#prep-ultrafilter), including its part (c), for filters in $B$); $S(B)$ is compact Hausdorff; and the clopen subsets of $S(B)$ are exactly the $U_b$ (a clopen set is compact, hence a finite union of basic opens). For $B=\mathcal P(Y)$, observe that these are the ultrafilters of 12E and that $S(\mathcal P(Y))$ is the space $\beta Y$ of 12.15(b).
- **(e)** **Theorem (cited)** (Stone duality; Johnstone, *Stone Spaces*, II.4): $B\mapsto S(B)$ is an equivalence between Boolean algebras and the opposite of compact Hausdorff spaces with a basis of clopen sets. Explain how (a)–(c) are the finite case.

<a id="prep-characters"></a>

**Prerequisite problem: characters of finite abelian groups ★★.** A character of a finite abelian group $A$ is a homomorphism $A\to\mathbb C^\times$; the characters form a group $\widehat A$ under pointwise multiplication.

- **(a)** Show every character takes values in roots of unity of order dividing $|A|$, and that $\widehat{C_n}\cong C_n$ after choosing a primitive $n$th root of unity.
- **(b)** *(Extension lemma.)* If $B\le A$ and $\chi$ is a character of $B$, prove $\chi$ extends to $A$. Add one element $a$ at a time: if $a^m\in B$ for least $m\ge1$, choose $z$ with $z^m=\chi(a^m)$ and set $a\mapsto z$.
- **(c)** Prove $\widehat{A\times B}\cong\widehat A\times\widehat B$.

<a id="problem-12-19"></a>

**Problem 12.19 [The dual group is exact] ★★**

- **(a)** Show $A\mapsto\widehat A$ is a contravariant functor and, using the extension lemma, that it sends short exact sequences of finite abelian groups to short exact sequences.
- **(b)** Prove $|\widehat A|=|A|$ by induction on $|A|$, using a cyclic subgroup $C$ and the sequence $0\to C\to A\to A/C\to0$. No classification theorem is needed.

<a id="prep-structure"></a>

**Prerequisite problem: the structure of finite abelian groups ★★.**

- **(a)** Let $a\in A$ have maximal order $n$. Prove every element's order divides $n$: if $b$ has order $m\nmid n$, find a prime power $p^k$ dividing $m$ but not $n$, and combine suitable powers of $a$ and $b$ into an element of order greater than $n$.
- **(b)** Using the [extension lemma](#prep-characters), extend a faithful character of $\langle a\rangle$ to a character $\chi$ of $A$. Show by (a) that $\chi$ takes values in the $n$th roots of unity, so it defines a retraction $A\to\langle a\rangle$. Deduce $A\cong\langle a\rangle\times\ker\chi$.
- **(c)** Conclude by induction that $A\cong\prod_iC_{n_i}$.

<a id="problem-12-20"></a>

**Problem 12.20 [Two proofs: Pontryagin duality for finite abelian groups] ★★★**

Theorem: the evaluation map $\operatorname{ev}_A:A\to\widehat{\widehat A}$, $a\mapsto(\chi\mapsto\chi(a))$, is an isomorphism.

- **(a) Traditional.** Use the [structure theorem](#prep-structure), $A\cong\prod_iC_{n_i}$. Using 12.19 and the prerequisite problem, choose isomorphisms $\widehat{C_n}\cong C_n$ and check $\operatorname{ev}$ on each factor.
- **(b) Categorical.** Prove $\operatorname{ev}$ is natural. Prove it is injective using the extension lemma: a nonzero $a$ has a character of $\langle a\rangle$ not killing it. Conclude from $|\widehat{\widehat A}|=|A|$.
- **(c) Compare.** Proof (a) builds an isomorphism $A\cong\widehat A$. Explain why naturality of an isomorphism $A\cong\widehat A$ cannot even be stated (compare 2.4(d)). Then prove the meaningful substitute: no choice of isomorphisms $\varphi_A:A\to\widehat A$ satisfies $\varphi_A=\widehat f\circ\varphi_A\circ f$ for every automorphism $f$ of $A$ (test $A=C_5$ and $f(a)=a^2$). Explain why the double dual is the right statement. Which proof would survive the passage to infinite discrete or compact abelian groups?

<a id="problem-12-21"></a>

**Problem 12.21 [The Fourier transform as a duality] ★★★**

Let $\mathbb C[A]$ be the group algebra with convolution, and $\mathbb C^{\widehat A}$ the algebra of functions on $\widehat A$ with pointwise operations.

- **(a)** Prove $\operatorname{Hom}_{\text{alg}}(\mathbb C[A],\mathbb C)\cong\operatorname{Hom}_{\text{grp}}(A,\mathbb C^\times)=\widehat A$ by recognizing the group algebra as left adjoint to the unit-group functor.
- **(b)** Define $\widehat f(\chi)=\sum_af(a)\chi(a)$. Prove it is an algebra map $\mathbb C[A]\to\mathbb C^{\widehat A}$.
- **(c)** Prove the orthogonality relation $\sum_{a}\chi(a)\overline{\psi(a)}=|A|\,\delta_{\chi\psi}$ by showing $\sum_a\chi(a)=0$ for nontrivial $\chi$. Deduce, using $|\widehat A|=|A|$ (12.19(b)), or by applying the relation to $\widehat A$ via 12.20, that the transform is an isomorphism with inverse $f(a)=|A|^{-1}\sum_\chi\widehat f(\chi)\chi(a^{-1})$.
- **(d)** Interpret (a)–(c): the points of the commutative algebra $\mathbb C[A]$ are the characters, and the Fourier transform is "evaluate every element at every point". Compare with 12.18(b), where the points of $\mathcal P(Y)$ were the homomorphisms to $\{0,1\}$.

<a id="section-12h"></a>

## 12H. Covering spaces and the Galois correspondence

**Prerequisites:** 1.11, 2.3, 2.6, 2.8, 4.6, 5.6, 5.8, and Section 12B. Base spaces $X$ are path connected and locally path connected unless stated. Covering spaces need not be connected (they are automatically locally path connected). With the book's convention for paths, a functor on $\Pi_1(X)$ restricts to a **left** action of $\pi_1(X,x)$ (compare 2.3); all $\pi_1$-sets below are left $\pi_1$-sets.

<a id="prep-coverings"></a>

**Prerequisite problem: covering maps and path lifting ★★.** A continuous $p:E\to X$ is a covering map if every $x$ has an open neighborhood $U$ with $p^{-1}(U)$ a disjoint union of opens each mapped homeomorphically onto $U$.

- **(a)** Show $p:\mathbb R\to S^1$, $p(s)=e^{2\pi is}$, is a covering map, as is $z\mapsto z^n$ on $S^1$ for $n\ne0$.
- **(b)** Prove unique path lifting for any covering $p:E\to X$: given $\gamma:[0,1]\to X$ and $e_0\in p^{-1}(\gamma(0))$, there is a unique lift starting at $e_0$. Use a [Lebesgue number](#prep-compact) for the pullback of the cover by evenly covered opens to subdivide $[0,1]$, and lift piece by piece through the sheet containing the current point. For uniqueness, show the set where two lifts agree is open and closed, and use that $[0,1]$ is connected (argue with a supremum, as in the [compactness prerequisite](#prep-compact)(a)).
- **(c)** Prove the same for homotopies $[0,1]^2\to X$, lifting a fine grid square by square. Deduce that endpoint-fixed homotopic paths have lifts with the same endpoint.
- **(d)** Do (b) explicitly for $p:\mathbb R\to S^1$ and the loop $s\mapsto e^{2\pi ins}$.

<a id="problem-12-22"></a>

**Problem 12.22 [The fiber functor] ★★**

- **(a)** For a covering $p:E\to X$, show that lifting makes $x\mapsto p^{-1}(x)$ a functor $\Pi_1(X)\to\mathbf{Set}$: a path class $[\gamma]:x\to y$ sends $e$ to the endpoint of the lift of $\gamma$ starting at $e$.
- **(b)** Show that a map of coverings over $X$ gives a natural transformation of fiber functors.
- **(c)** Restrict to $\pi_1(X,x)$ to obtain a left action on the fiber $p^{-1}(x)$ (a covariant functor on a one-object category is a left action, 2.3; check the order of composition). Prove $E$ is path connected iff the action is transitive, and identify the stabilizer of $e$ with $p_*\pi_1(E,e)$.

<a id="prep-vk-basepoints"></a>

**Prerequisite problem: van Kampen with several base points ★★★.** Let $X=U\cup V$ as in 12.4, and let $A\subseteq X$ meet every path component of $U$, $V$, and $U\cap V$. Write $\Pi_1(W)_A$ for the full subgroupoid of $\Pi_1(W)$ on $A\cap W$.

- **(a)** For each $y\in X$ choose a path $\gamma_y$ from a point of $A$ to $y$: constant if $y\in A$, inside $U\cap V$ if $y\in U\cap V$, and inside $U$ or $V$ otherwise. Show that $[\alpha:y\to z]\mapsto[\gamma_z^{-1}\alpha\gamma_y]$ defines retractions $r_W:\Pi_1(W)\to\Pi_1(W)_A$ for $W=U,V,U\cap V$, compatible with the inclusions.
- **(b)** Using these retractions and the all-points pushout of 12.5, prove that the square of the groupoids $\Pi_1(W)_A$ is a pushout.
- **(c)** Recover 12.6 as the case where $A$ is a single point.

<a id="problem-12-23"></a>

**Problem 12.23 [Two proofs: $\pi_1(S^1)\cong\mathbb Z$] ★★★**

- **(a) Traditional.** For a loop $\gamma$ at $1$, define $\deg\gamma=\widetilde\gamma(1)$, where $\widetilde\gamma$ is the lift starting at $0$. Use the prerequisite problem to show $\deg$ is well defined on classes, is a homomorphism, is surjective (consider $s\mapsto e^{2\pi ins}$), and is injective (contract a lift in $\mathbb R$ by a straight-line homotopy).
- **(b) Categorical.** Cover $S^1$ by two open arcs $U,V$ whose intersection has two components, and take one base point in each component. Use the [several-base-point van Kampen theorem](#prep-vk-basepoints) with $A$ the two base points. Compute the pushout of groupoids: $U$ and $V$ contribute one arrow each between the two base points, and $U\cap V$ contributes only identities. Deduce that the vertex group is free on one generator.
- **(c) Compare.** Which proof needed a covering space? Which needed the fact that a contractible open set has trivial $\Pi_1$ between any two of its points? How does (b) resolve the difficulty noted in 12.6(c)?
- **(d)** *(Brouwer in dimension two.)* Suppose $r:D^2\to S^1$ satisfies $ri=1$ for the inclusion $i:S^1\to D^2$. Apply $\pi_1$ at a base point of $S^1$, using $\pi_1(D^2)=0$ (straight-line homotopies; $D^2$ is the disk of the [background before 2.8](#prep-pasting)), to get a contradiction. Deduce that every continuous $f:D^2\to D^2$ has a fixed point. Otherwise let $r(x)=x+t(x)(x-f(x))$, where $t(x)\ge0$ is the larger root of $\lvert x+t(x-f(x))\rvert^2=1$: the point where the ray from $f(x)$ through $x$ leaves the disk. Show $r$ is continuous (quadratic formula) and that $r(x)=x$ for $x\in S^1$ (there $x\cdot(x-f(x))=1-x\cdot f(x)\ge0$). Explain why the contradiction is the statement that a functor preserves the equation $ri=1$, so it sends split monos to split monos (compare 1.11), and why the same argument in dimension $n$ needs a functor that sees $S^{n-1}$ (it is $\widetilde H_{n-1}$; see *Topology Through Problems, Volume II*).

<a id="prep-universal-cover"></a>

**Prerequisite problem: constructing the universal cover (Challenge ★★★).** Call $X$ *semilocally simply connected* if every point has a neighborhood $U$ such that every loop in $U$ is null-homotopic in $X$. Assume $X$ is path connected, locally path connected, and semilocally simply connected, and fix $x\in X$.

- **(a)** Let $\widetilde X$ be the set of endpoint-fixed homotopy classes $[\gamma]$ of paths starting at $x$, with $p[\gamma]=\gamma(1)$. For a path-connected open $U$ as above containing $\gamma(1)$, let $U_{[\gamma]}$ be the set of classes $[\eta\gamma]$ (first $\gamma$, then $\eta$) with $\eta$ a path in $U$. Show these sets form a basis of a topology.
- **(b)** Show $p$ maps each $U_{[\gamma]}$ bijectively onto $U$, that the sets $U_{[\gamma]}$ over a fixed $U$ are disjoint or equal, and conclude $p$ is a covering map. Where does semilocal simple connectivity enter?
- **(c)** Show $\widetilde X$ is path connected (lift the path $t\mapsto\gamma(st)$) and simply connected (a loop at $[c_x]$ projects to a loop whose lift ends at its own class, so that class is trivial).
- **(d)** Show that a loop class $g\in\pi_1(X,x)$ acts on $\widetilde X$ by $[\gamma]\cdot g=[\gamma g]$ (first $g$, then $\gamma$). Prove this is a free **right** action by deck transformations (homeomorphisms of $\widetilde X$ over $X$) that is transitive on each fiber.
- **(e)** Show that the real line, the circle, and any graph (a space obtained from a discrete set of vertices by attaching $1$-cells, as in 4.2(e)) satisfy the hypotheses. The Hawaiian earring does not; explain why.

<a id="problem-12-24"></a>

**Problem 12.24 [Coverings are $\pi_1$-sets] ★★★**

Let $G=\pi_1(X,x)$.

- **(a)** Assume $X$ is semilocally simply connected, and let $\widetilde X\to X$ be the [universal cover](#prep-universal-cover). Show its fiber over $x$ is $G$ with the left regular action, so that the fiber action of 12.22(c) and the deck action of the prerequisite (d) commute.
- **(b)** Use the free right action of $G$ on $\widetilde X$ by deck transformations from the prerequisite problem. For a left $G$-set $S$, construct $\widetilde X\times_GS$, the quotient of $\widetilde X\times S$ by $(\tilde xg,s)\sim(\tilde x,gs)$, and show it is a covering whose fiber over $x$ is $S$ with its given left action.
- **(c)** Prove that the fiber functor is an equivalence between coverings of $X$ and left $G$-sets, using 2.6. For full faithfulness, use unique lifting; for essential surjectivity, use (b).
- **(d)** Compare $\widetilde X\times_GS$ with the induction formula $k[G]\otimes_{k[H]}V$ of Chapter 5. What plays the role of the bimodule?

<a id="problem-12-25"></a>

**Problem 12.25 [Transfer: a Galois correspondence without fields] ★★★**

- **(a)** In left $G$-sets, prove $\operatorname{Aut}(G/H)\cong N(H)/H$, where $N(H)=\{g:gHg^{-1}=H\}$ is the normalizer (the natural map $n\mapsto(xH\mapsto xnH)$ reverses the order of multiplication; compose with inversion), and that a $G$-map $G/H\to G/K$ exists iff $H$ is conjugate to a subgroup of $K$.
- **(b)** Translate through 12.24: connected coverings of $X$ correspond to conjugacy classes of subgroups of $\pi_1(X,x)$; based connected coverings correspond to subgroups; the deck transformation group of the covering for $H$ is $N(H)/H$; and the covering is regular (deck group transitive on fibers) iff $H$ is normal.
- **(c)** Compare with the fundamental theorem 5.8: list the analogues of the fixed field, the Galois group, normal extensions, and the degree. In the dictionary, which side is "fields" and which is "subgroups", and why is the correspondence inclusion-reversing in both cases?
- **(d)** *(Challenge ★★★: Grothendieck's Galois theory, split case.)* Let $L/K$ be finite Galois with group $\Gamma$. Consider the category of $K$-algebras isomorphic to finite products $E_1\times\cdots\times E_r$ of intermediate fields of $L/K$. Prove that $A\mapsto\operatorname{Hom}_K(A,L)$ is an equivalence from this category to the opposite of finite $\Gamma$-sets. Show $\operatorname{Hom}_K(E,L)\cong\Gamma/\operatorname{Gal}(E)$ as $\Gamma$-sets using the extension of embeddings in the [Galois prerequisite](#prep-galois); show $K$-maps $E\to E'$ match $\Gamma$-maps $\Gamma/\operatorname{Gal}(E')\to\Gamma/\operatorname{Gal}(E)$ using 5.8 and (a); and show products of algebras go to disjoint unions. Explain why 5.8 and 12.24–12.25 are two instances of one categorical pattern.

<a id="section-12i"></a>

## 12I. Smooth manifolds as local data

**Prerequisites:** Chapters 2, 3, 6, the [metric-space prerequisite](#prep-metric), 9.4, 10.1, the [dimension-shifting prerequisite](#prep-injective), and 12C; the [compactness prerequisite](#prep-compact) of 12B (compactness of closed balls and spheres, of closed subsets and of continuous images); part (c) of the [Urysohn prerequisite](#prep-urysohn) of 12E (compact subsets of Hausdorff spaces are closed; compact-to-Hausdorff bijections); and 1.16–1.17 for 12.29. 12.26(d) and 12.28(c) compare with 12D and 12.11, 12.27 with 12G, and 12.31 with 12.23. From outside this book, assume only undergraduate multivariable calculus and linear algebra: partial derivatives and Jacobians, the chain rule in $\mathbb R^n$, equality of mixed partials, the fundamental theorem of calculus, and differentiation under the integral sign for smooth integrands over a compact interval. Everything else is built below.

**Rigor and conventions.** This section follows the foundations of F. W. Warner, *Foundations of Differentiable Manifolds and Lie Groups* (Chapters 1, 2, 4, 5). "Smooth" means $C^\infty$. A manifold is Hausdorff and second countable, and a differentiable structure is a *maximal* atlas. Tangent vectors are derivations of germs; Warner writes $\widetilde F_m$ for germs at $m$, $F_m$ for those vanishing at $m$, and identifies $T_mM$ with $(F_m/F_m^2)^*$. Here these are $C^\infty_{M,p}$, $\mathfrak m_p$, and $(\mathfrak m_p/\mathfrak m_p^2)^*$. The coordinate functions of a chart are smooth on its domain; this is used throughout.

<a id="prep-bump"></a>

**Prerequisite problem: bump functions ★★.**

- **(a)** Prove $f(t)=e^{-1/t}$ for $t>0$, $f(t)=0$ for $t\le0$, is smooth: by induction its derivatives on $t>0$ are $p_k(1/t)e^{-1/t}$ for polynomials $p_k$, and each tends to $0$ as $t\to0^+$.
- **(b)** Show $g(t)=f(t)/(f(t)+f(1-t))$ is smooth, equal to $0$ for $t\le0$ and $1$ for $t\ge1$.
- **(c)** For $0<r<R$, construct a smooth $h:\mathbb R^n\to[0,1]$ equal to $1$ on the closed ball of radius $r$ and $0$ outside the ball of radius $R$.
- **(d)** For compact $K$ inside open $U\subseteq\mathbb R^n$, construct a smooth $\varphi:\mathbb R^n\to[0,1]$ equal to $1$ on a neighborhood of $K$ with support (the closure of $\{\varphi\ne0\}$) a compact subset of $U$.

<a id="prep-ift"></a>

**Prerequisite problem: the inverse function theorem (Challenge ★★★).**

- **(a)** *(Contraction mapping.)* If $X$ is a complete metric space and $T:X\to X$ satisfies $d(Tx,Ty)\le c\,d(x,y)$ with $c<1$, prove $T$ has a unique fixed point, the limit of $T^nx_0$.
- **(b)** *(Mean value inequality.)* If $F$ is $C^1$ on a convex open set, prove $|F(x)-F(y)|\le\sup\|DF\|\,|x-y|$ by applying the fundamental theorem of calculus to $t\mapsto F(y+t(x-y))$. Here $\|\cdot\|$ is the operator norm; prove $\lvert\int_0^1v(t)\,dt\rvert\le\int_0^1\lvert v(t)\rvert\,dt$ for vector-valued $v$ by pairing with the unit vector in the direction of $\int_0^1v$.
- **(c)** Let $F:U\to\mathbb R^n$ be smooth on open $U\subseteq\mathbb R^n$ with $DF(a)$ invertible. Reduce to $a=0$, $F(0)=0$, $DF(0)=I$. For small $y$, show $x\mapsto x-F(x)+y$ is a contraction of a small closed ball into itself, so $F$ is a bijection from a neighborhood of $0$ onto a neighborhood of $0$. Prove the inverse is continuous, then differentiable with $D(F^{-1})=(DF)^{-1}\circ F^{-1}$, then smooth (matrix inversion is smooth). (Shrink the ball so that $\|DF(x)-I\|\le\frac12$ on it; then $DF(x)$ is invertible there.)
- **(d)** *(Local immersion theorem.)* If $F:U\to\mathbb R^m$ is smooth and $DF(a)$ is injective, prove there are a diffeomorphism $\psi$ of a neighborhood of $F(a)$ and a neighborhood $W$ of $a$ such that $\psi\circ F$ is the inclusion $x\mapsto(x,0)$ on $W$. Deduce: if $DF$ is injective at every point of $U$ and $F$ is a homeomorphism onto its image, then a map $g:X\to U$ from an open subset $X$ of some $\mathbb R^p$ (or, once manifolds are defined, from a manifold) is smooth iff $F\circ g$ is smooth. (Injectivity of $DF$ at one point is not enough: try $F(x)=(x^3,0)$ and $g(t)=t^{1/3}$.)
- **(e)** *(Regular values.)* If $F:\mathbb R^{n}\to\mathbb R^m$ is smooth and $DF(x)$ is surjective at every $x\in F^{-1}(c)$, prove that near each such $x$, after a permutation of coordinates, $F^{-1}(c)$ is the graph of a smooth function of $n-m$ variables.

<a id="prep-manifolds"></a>

**Prerequisite problem: smooth manifolds and smooth maps ★★.** A topological $n$-manifold is a Hausdorff, second countable space in which every point has an open neighborhood homeomorphic to an open subset of $\mathbb R^n$. A chart is such a homeomorphism $\varphi:U\to\varphi(U)$; two charts are compatible if $\varphi'\circ\varphi^{-1}$ and $\varphi\circ\varphi'^{-1}$ are smooth on $\varphi(U\cap U')$ and $\varphi'(U\cap U')$. A **differentiable structure** is a maximal family of pairwise compatible charts covering $M$. A continuous $f:M\to N$ is smooth if $\psi\circ f\circ\varphi^{-1}$ is smooth for all charts.

- **(a)** Prove every atlas of compatible charts lies in a unique maximal one. Why does the definition use the maximal atlas rather than a chosen atlas?
- **(b)** Make $S^n$ a smooth manifold with the two stereographic projections; compute the transition map $x\mapsto x/|x|^2$. Using [regular values](#prep-ift), show more generally that $F^{-1}(c)\subseteq\mathbb R^N$ is a smooth manifold when $c$ is a regular value; apply this to $S^n$ and to $O(n)=F^{-1}(I)$ for $F:M_n(\mathbb R)\to\operatorname{Sym}_n(\mathbb R)$, $F(A)=A^TA$, with values in the symmetric matrices (solve $A^TH+H^TA=S$ with $H=AS/2$).
- **(c)** Prove a continuous $f:M\to N$ is smooth iff $g\circ f$ is smooth (on $f^{-1}V$) for every open $V\subseteq N$ and smooth $g:V\to\mathbb R$.
- **(d)** Show smooth manifolds and smooth maps form a category $\mathbf{Man}$ with finite products, and that open subsets inherit structures.

<a id="prep-hadamard"></a>

**Prerequisite problem: Hadamard's lemma ★★.** Let $U\subseteq\mathbb R^n$ be open and star-shaped about $p$, and $f$ smooth on $U$.

- **(a)** Prove $f(x)=f(p)+\sum_i(x_i-p_i)g_i(x)$ with $g_i(x)=\int_0^1\partial_if(p+t(x-p))\,dt$ smooth and $g_i(p)=\partial_if(p)$.
- **(b)** Deduce that if $f(p)=0$ and all $\partial_if(p)=0$, then $f$ is a finite sum of products of two smooth functions vanishing at $p$.

<a id="prep-partitions"></a>

**Prerequisite problem: partitions of unity (Challenge ★★★).** A smooth partition of unity subordinate to an open cover $\{U_\alpha\}$ is a family of smooth $\psi_i:M\to[0,1]$ with locally finite supports, each inside some $U_\alpha$, and $\sum_i\psi_i=1$.

- **(a)** Let $M$ be compact. For each $p$ choose a chart and concentric coordinate balls $B_p\subset B'_p$ about $p$ with $\overline{B'_p}$ compact and inside a member of the cover. Finitely many $B_i=B_{p_i}$ cover $M$. Using [bump functions](#prep-bump), take smooth $\rho_i\ge0$ positive on $B_i$ with support in $\overline{B'_i}$, explain why $\rho_i$ extended by $0$ is smooth on $M$ (its support is compact, hence closed in the Hausdorff space $M$), and set $\psi_i=\rho_i/\sum_j\rho_j$.
- **(b)** For general $M$, use second countability to choose a countable basis of coordinate balls with compact closures, and build compact sets $K_1\subseteq\operatorname{int}K_2\subseteq K_2\subseteq\cdots$ with union $M$; set $K_0=K_{-1}=\varnothing$. Apply the argument of (a) to each compact "annulus" $K_{j+1}\setminus\operatorname{int}K_j$ inside the open set $\operatorname{int}K_{j+2}\setminus K_{j-1}$, and normalize. Check local finiteness.
- **(c)** Deduce: for closed $A\subseteq$ open $U\subseteq M$ there is a smooth $\varphi:M\to[0,1]$ equal to $1$ on $A$ with support in $U$; every germ at $p$ is the germ of a globally defined smooth function; and $M$ has a smooth *proper* function $h:M\to[0,\infty)$ (one with compact sublevel sets), namely $h=\sum_jj\psi_j$ for a suitable countable partition.

<a id="prep-whitney"></a>

**Prerequisite problem: compact manifolds embed in Euclidean space ★★★.** Let $M$ be compact. Choose charts $\varphi_i:U_i\to\mathbb R^n$, $i=1,\ldots,k$, open $V_i$ with $\overline V_i\subseteq U_i$ covering $M$, and smooth $\rho_i$ equal to $1$ on $V_i$ with support in $U_i$.

- **(a)** Show $F=(\rho_1\varphi_1,\ldots,\rho_k\varphi_k,\rho_1,\ldots,\rho_k):M\to\mathbb R^{k(n+1)}$ is smooth and injective: if $F(p)=F(q)$ and $p\in V_i$, then $\rho_i(q)=1$, so $q\in U_i$ and $\varphi_i(p)=\varphi_i(q)$.
- **(b)** Show $F$ has injective derivative in charts, since $\rho_i\varphi_i=\varphi_i$ on $V_i$.
- **(c)** Using compactness and the [cube-embedding prerequisite](#prep-urysohn)(c), show $F$ is a homeomorphism onto its image. Conclude from the [inverse function theorem](#prep-ift)(d) that a map $g:X\to M$ is smooth iff $F\circ g$ is smooth.

<a id="prep-vector-bundles"></a>

**Prerequisite problem: vector bundles ★★★.** A smooth rank-$r$ vector bundle is a smooth map $\pi:E\to M$ with a vector-space structure on each fiber, locally isomorphic to $U\times\mathbb R^r$ by fiberwise linear diffeomorphisms (local trivializations). A section is a smooth $s:M\to E$ with $\pi s=1$. A *bundle map over* a smooth $f:M\to N$, from $E\to M$ to $F\to N$, is a smooth map $E\to F$ covering $f$ and linear on each fiber; vector bundles over $M$ form a category with bundle maps over $1_M$.

- **(a)** Show that transition functions $g_{ij}:U_i\cap U_j\to\operatorname{GL}_r(\mathbb R)$ are smooth and satisfy $g_{ij}g_{jk}=g_{ik}$. Conversely, show that such a smooth cocycle on a countable open cover defines a bundle by gluing the $U_i\times\mathbb R^r$; check that the glued space is Hausdorff and second countable.
- **(b)** Build the tangent bundle $TM$ from the Jacobians of the transition maps of an atlas; the cocycle identity is the chain rule.
- **(c)** Show sections form a $C^\infty(M)$-module $\Gamma(E)$, and that $U\mapsto\Gamma(E|_U)$ is a sheaf of modules.
- **(d)** Define direct sums, duals, and $\operatorname{Hom}$ of bundles by applying the same constructions to transition functions. If a bundle map $E\to F$ has constant rank, prove its kernel and image are subbundles (use the [inverse function theorem](#prep-ift) or a local-frame argument).
- **(e)** Prove a rank-$r$ bundle with $r$ everywhere linearly independent sections is trivial.

<a id="prep-forms"></a>

**Prerequisite problem: differential forms ★★★.**

- **(a)** For a vector space $V$ of dimension $n$, let $\Lambda^kV^*$ be the space of alternating $k$-linear forms. Define the wedge product, show $\dim\Lambda^kV^*=\binom nk$, and that $\Lambda V^*$ is a graded-commutative algebra.
- **(b)** On open $U\subseteq\mathbb R^n$, a $k$-form is $\omega=\sum_If_I\,dx_{i_1}\wedge\cdots\wedge dx_{i_k}$ with smooth $f_I$. Define $d\omega=\sum_I\sum_j\partial_jf_I\,dx_j\wedge dx_I$. Prove $d^2=0$ (equality of mixed partials) and the Leibniz rule $d(\omega\wedge\eta)=d\omega\wedge\eta+(-1)^k\omega\wedge d\eta$.
- **(c)** Prove $d$ is the unique operator that is $\mathbb R$-linear, satisfies Leibniz and $d^2=0$, and on functions gives the differential. For smooth $\varphi:U\to U'$ between open subsets of Euclidean spaces, define the pullback by $(\varphi^*\omega)_x(v_1,\ldots,v_k)=\omega_{\varphi(x)}(D\varphi(x)v_1,\ldots,D\varphi(x)v_k)$, and prove $(\psi\varphi)^*=\varphi^*\psi^*$, $\varphi^*(\omega\wedge\eta)=\varphi^*\omega\wedge\varphi^*\eta$, and $\varphi^*df=d(f\varphi)$. Deduce that $d$ commutes with pullback (the chain rule; compute both sides on $f\,dx_I$ using $\varphi^*dx_i=d\varphi_i$). Define a $k$-form on a manifold $M$ as a family $\omega_\alpha\in\Omega^k(\varphi_\alpha(U_\alpha))$, one for each chart of an atlas, with $(\varphi_\beta\varphi_\alpha^{-1})^*\omega_\beta=\omega_\alpha$ on overlaps (equivalently, a section of a bundle $\Lambda^kT^*M$ built as in the [vector-bundle prerequisite](#prep-vector-bundles)(d)). Deduce that $k$-forms and $d$ are defined on any manifold, forming a sheaf of complexes $\Omega^\bullet_M$, with pullback along smooth maps of manifolds.
- **(d)** For a $1$-form $\omega$ and a smooth path $\gamma$, define $\int_\gamma\omega=\int_0^1\omega_{\gamma(t)}(\gamma'(t))\,dt$. Show it is invariant under reparametrization by an increasing diffeomorphism of $[0,1]$ and changes sign under $t\mapsto1-t$, that $\int_\gamma df=f(\gamma(1))-f(\gamma(0))$, and that the closed form $\frac{x\,dy-y\,dx}{x^2+y^2}$ integrates to $2\pi$ around the unit circle, so it is not exact on $\mathbb R^2\setminus\{0\}$.

<a id="prep-poincare"></a>

**Prerequisite problem: the Poincaré lemma and homotopy invariance (Challenge ★★★).**

- **(a)** Let $U\subseteq\mathbb R^n$ be star-shaped about $0$. Define $K:\Omega^k(U)\to\Omega^{k-1}(U)$ by $(K\omega)_x(v_1,\ldots,v_{k-1})=\int_0^1t^{k-1}\omega_{tx}(x,v_1,\ldots,v_{k-1})\,dt$. Prove $dK+Kd=1$ on $\Omega^k$ for $k\ge1$, and $Kd f=f-f(0)$ on functions. Conclude that closed forms of positive degree on $U$ are exact.
- **(b)** For $\pi:M\times\mathbb R\to M$ and $s:M\to M\times\mathbb R$, $s(x)=(x,0)$, define $K$ on forms of $M\times\mathbb R$ by "integrating the $dt$-component from $0$ to $t$". In a chart, $K(f\,\pi^*\alpha)=0$ and $K(f\,dt\wedge\pi^*\alpha)=(\int_0^tf(x,u)\,du)\,\pi^*\alpha$. Check that $K$ is well defined and that $1-\pi^*s^*=dK+Kd$ in each degree. (With $dt$ written on the left, as here, there is no sign; Bott–Tu write $dt$ on the right and obtain a sign.)
- **(c)** Deduce that $\pi^*$ and $s^*$ are inverse isomorphisms on cohomology, and that smoothly homotopic maps (smooth maps $M\times\mathbb R\to N$) induce the same map on de Rham cohomology.

<a id="problem-12-26"></a>

**Problem 12.26 [Manifolds as locally ringed spaces] ★★**

- **(a)** Prove that $C^\infty_M$, $U\mapsto C^\infty(U)$, is a sheaf of $\mathbb R$-algebras.
- **(b)** Prove the stalk $C^\infty_{M,p}$ is a local ring whose maximal ideal $\mathfrak m_p$ consists of the germs vanishing at $p$: a germ not vanishing at $p$ is invertible near $p$.
- **(c)** Using the [manifold prerequisite](#prep-manifolds)(c), prove that a continuous $f:M\to N$ is smooth iff pulling back along $f$ sends $C^\infty_N(V)$ into $C^\infty_M(f^{-1}V)$ for every open $V$. A morphism of spaces with a sheaf of $\mathbb R$-algebras is a pair $(f,f^\#)$: a continuous $f$ and $\mathbb R$-algebra maps $f^\#:\mathcal O_N(V)\to\mathcal O_M(f^{-1}V)$ compatible with restriction (compare the 12D introduction). Show that every $\mathbb R$-algebra map $C^\infty_{N,q}\to\mathbb R$ is evaluation at $q$ (its kernel is a maximal ideal, hence $\mathfrak m_q$ by (b)), and deduce that for manifolds $f^\#$ is the pullback $f^*$. Conclude that $\mathbf{Man}$ is a full subcategory of spaces with a sheaf of $\mathbb R$-algebras, and that the induced maps on stalks are automatically local.
- **(d)** Compare with affine schemes (12D). Show that, unlike $A_f$ for $D(f)$, the ring $C^\infty(\mathbb R)[1/x]$ is not $C^\infty(\mathbb R\setminus\{0\})$: consider $\sin(1/x)$. What replaces localization for manifolds?

<a id="problem-12-27"></a>

**Problem 12.27 [Transfer: points are characters] ★★★**

Let $M$ be compact.

- **(a)** Prove every $\mathbb R$-algebra map $\chi:C^\infty(M)\to\mathbb R$ is evaluation at a unique point. If for every $p$ some $f_p\in\ker\chi$ has $f_p(p)\ne0$, use compactness to get finitely many with $g=\sum f_{p_i}^2>0$; then $g\in\ker\chi$ is invertible, a contradiction. If all of $\ker\chi$ vanishes at $p$, then $f-\chi(f)\in\ker\chi$ gives $\chi(f)=f(p)$.
- **(b)** Show the topology of $M$ is the weakest making all $f\in C^\infty(M)$ continuous, using [partitions of unity](#prep-partitions)(c).
- **(c)** Prove every $\mathbb R$-algebra map $\phi:C^\infty(N)\to C^\infty(M)$, with $N$ compact, is $f^*$ for a unique smooth $f:M\to N$. Define $f$ pointwise using (a) for $N$, and prove smoothness with the [embedding prerequisite](#prep-whitney).
- **(d)** Conclude that $M\mapsto C^\infty(M)$ is a fully faithful functor from compact manifolds to the opposite of $\mathbb R$-algebras. Compare with 12.18(b) and 12.21(a): in each case points are homomorphisms to the base, and maps of spaces are homomorphisms of function algebras.
- **(e)** *(Challenge ★★★.)* Remove compactness in (a): with a smooth proper $h\ge0$, set $c=\chi(h)$ and run the argument of (a) on the compact set $h^{-1}[0,c+1]$, using $h-c$ to handle points outside it.

<a id="problem-12-28"></a>

**Problem 12.28 [Two proofs: the chain rule and the tangent space] ★★★**

Consider three definitions of $T_pM$: *coordinate vectors* (pairs of a chart at $p$ and $v\in\mathbb R^n$, with $(\varphi,v)\sim(\varphi',D(\varphi'\varphi^{-1})(\varphi(p))v)$); *derivations* ($\mathbb R$-linear $D:C^\infty_{M,p}\to\mathbb R$ with $D(fg)=f(p)Dg+g(p)Df$); and the *Zariski tangent space* $(\mathfrak m_p/\mathfrak m_p^2)^*$.

- **(a) Traditional.** Define $T_pf$ in coordinates by the Jacobian, check it respects $\sim$, and prove the chain rule $T_p(gf)=T_{f(p)}g\circ T_pf$ by multiplying Jacobians.
- **(b) Categorical.** Define $T_pf(D)=D\circ f^*$ on derivations, where $f^*:C^\infty_{N,f(p)}\to C^\infty_{M,p}$. Show $T_p(gf)=T_{f(p)}g\circ T_pf$ follows from $(gf)^*=f^*g^*$ alone. Then prove the three definitions agree: a derivation kills constants and $\mathfrak m_p^2$, so derivations are $(\mathfrak m_p/\mathfrak m_p^2)^*$; by [Hadamard's lemma](#prep-hadamard), $\mathfrak m_p/\mathfrak m_p^2$ has basis the classes of $x_i-x_i(p)$, so the $\partial/\partial x_i|_p$ form a basis, and the matrix of $T_pf$ is the Jacobian.
- **(c) Compare.** In (b), where did the multivariable chain rule go? Which definition makes sense for affine schemes? Compute the Zariski tangent space of $k[x]/(x^2)$ at its single point, and relate it to the nonreduced fiber of 12.11.
- **(d)** Using the [vector-bundle prerequisite](#prep-vector-bundles)(b), assemble the $T_pM$ into $TM$ and show $T:\mathbf{Man}\to\mathbf{Man}$ is a functor. Show $TM$ is a vector bundle and $Tf$ a bundle map.

<a id="problem-12-29"></a>

**Problem 12.29 [Vector bundles are projective modules (Serre–Swan)] ★★★**

- **(a)** Prove that $\Gamma$ is a fully faithful functor from vector bundles over $M$ to $C^\infty(M)$-modules. For faithfulness, every vector in a fiber extends to a global section. For fullness, show a $C^\infty(M)$-linear $\phi:\Gamma(E)\to\Gamma(F)$ is *pointwise*: if $s(p)=0$, write $s=\sum f_is_i$ near $p$ in a local frame with $f_i(p)=0$, extend with a bump function, and conclude $\phi(s)(p)=0$.
- **(b)** Let $M$ be compact. Using finitely many trivializations and a partition of unity, construct a surjective bundle map $M\times\mathbb R^N\to E$. Let $K$ be its kernel, a subbundle. Using a fiberwise inner product on $M\times\mathbb R^N$, show the orthogonal complement $K^\perp$ maps isomorphically onto $E$, so $E\oplus K\cong M\times\mathbb R^N$. Deduce $\Gamma(E)$ is finitely generated projective.
- **(c)** Conversely, a finitely generated projective module $P$ is the image of an idempotent matrix $e\in M_N(C^\infty(M))$ (1.16, 6.2). Show $\operatorname{rank}e(p)=\operatorname{tr}e(p)$ is continuous and integer-valued, hence locally constant, so $\operatorname{im}e$ is a subbundle with $\Gamma(\operatorname{im}e)\cong P$.
- **(d)** Conclude, using 2.6, that for compact connected $M$, $\Gamma$ is an equivalence between vector bundles and finitely generated projective $C^\infty(M)$-modules. Read (c) as "idempotents split" (1.16–1.17) in bundles.
- **(e)** Show $TS^2\oplus(S^2\times\mathbb R)\cong S^2\times\mathbb R^3$ using the normal line. Explain why $\Gamma(TS^2)$ being free would give a nowhere-vanishing vector field. **Theorem (cited)** (hairy ball theorem; Milnor, *Topology from the Differentiable Viewpoint*, §5): no such field exists. So $\Gamma(TS^2)$ is projective but not free.

<a id="problem-12-30"></a>

**Problem 12.30 [De Rham cohomology: functoriality, Mayer–Vietoris, and fine resolutions] ★★★**

- **(a)** Show $H^k_{dR}(M)=\ker d/\operatorname{im}d$ on $\Omega^k(M)$ is a contravariant functor $\mathbf{Man}\to\mathbf{Vect}_{\mathbb R}$, with a graded-commutative product from $\wedge$.
- **(b)** Using the [Poincaré prerequisite](#prep-poincare), show smoothly homotopic maps induce equal maps, and $H^\bullet_{dR}$ of a star-shaped open set is $\mathbb R$ in degree $0$ and $0$ otherwise.
- **(c)** *(Mayer–Vietoris.)* For $M=U\cup V$ open, prove $0\to\Omega^\bullet(M)\to\Omega^\bullet(U)\oplus\Omega^\bullet(V)\to\Omega^\bullet(U\cap V)\to0$ is exact, where the first map is $\omega\mapsto(\omega|_U,\omega|_V)$ and the second is $(\alpha,\beta)\mapsto\alpha|_{U\cap V}-\beta|_{U\cap V}$. For surjectivity, take a partition of unity $\{\rho_U,\rho_V\}$ subordinate to $\{U,V\}$; for $\omega$ on $U\cap V$, explain why $\rho_V\omega$ extends by $0$ to a smooth form on $U$ and $-\rho_U\omega$ extends by $0$ to $V$, and why their difference is $\omega$. Obtain the long exact sequence from 10.1. Explain why this is the sheaf condition of 12.7 for a two-set cover, extended to the right by exactness.
- **(d)** Compute $H^\bullet_{dR}(S^n)$ by induction on $n$, starting at $S^0$ (two points), covering $S^n$ by the complements of the poles. For $U\cap V\cong\mathbb R^n\setminus\{0\}$ (stereographic projection) use $x\mapsto x/\lvert x\rvert$ and the smooth homotopy $H(x,t)=(1-g(t))x+g(t)x/\lvert x\rvert$, with $g$ from the [bump prerequisite](#prep-bump)(b), to compare it with $S^{n-1}$ by (b).
- **(e)** *(Challenge ★★★: Warner's fine-resolution argument.)* *Definitions.* Fix an open cover $\mathcal U=\{U_\alpha\}$ of $M$, and write $U_{\alpha_0\cdots\alpha_p}=U_{\alpha_0}\cap\cdots\cap U_{\alpha_p}$. For a sheaf $\mathcal F$ of vector spaces, the Čech cochains are $\check C^p(\mathcal U,\mathcal F)=\prod_{\alpha_0,\ldots,\alpha_p}\mathcal F(U_{\alpha_0\cdots\alpha_p})$, with differential $(\delta c)_{\alpha_0\cdots\alpha_{p+1}}=\sum_i(-1)^ic_{\alpha_0\cdots\widehat{\alpha_i}\cdots\alpha_{p+1}}$ (restricted), and $\check H^p(\mathcal U,\mathcal F)$ is its cohomology; $\check H^0(\mathcal U,\mathcal F)=\mathcal F(M)$ by the sheaf condition. A sequence of sheaves is *exact* if it is exact on stalks (9.4). A sheaf of $C^\infty_M$-modules is *fine* if for $\mathcal U$ there are module endomorphisms $\psi_\alpha$ of $\mathcal F$ with $\operatorname{supp}\psi_\alpha\subseteq U_\alpha$, locally finite, and $\sum_\alpha\psi_\alpha=1$ (multiplication by a partition of unity indexed by $\mathcal U$ does this for $\Omega^q$). Now: (i) show that a fine $\mathcal F$ has $\check H^p(\mathcal U,\mathcal F)=0$ for $p>0$, using $(hc)_{\alpha_0\cdots\alpha_{p-1}}=\sum_\alpha\psi_\alpha c_{\alpha\alpha_0\cdots\alpha_{p-1}}$ as a contracting homotopy. (ii) Let $\mathcal Z^q\subseteq\Omega^q$ be the sheaf of closed $q$-forms, so $\mathcal Z^0=\underline{\mathbb R}$ is the sheaf of locally constant functions. Show that $0\to\mathcal Z^q\to\Omega^q\xrightarrow{d}\mathcal Z^{q+1}\to0$ is an exact sequence of sheaves (Poincaré lemma). (iii) Suppose every nonempty finite intersection $U_{\alpha_0\cdots\alpha_p}$ is diffeomorphic to a star-shaped open subset of $\mathbb R^n$ (such *good covers* exist; we do not prove this). Show that the sequence in (ii) stays exact on Čech cochains of $\mathcal U$, because $H^{q+1}_{dR}=0$ on each intersection (b). Take the long exact sequence (10.1) and use (i), as in the [dimension-shifting prerequisite](#prep-injective)(d) with "fine" in place of "injective", to get $\check H^p(\mathcal U,\mathcal Z^q)\cong\check H^{p-1}(\mathcal U,\mathcal Z^{q+1})$ for $p\ge2$ and $\check H^1(\mathcal U,\mathcal Z^q)\cong H^{q+1}_{dR}(M)$. Conclude by induction that $H^p_{dR}(M)\cong\check H^p(\mathcal U,\underline{\mathbb R})$. **Theorem (cited)** (de Rham; Warner, Ch. 5): $H^\bullet_{dR}(M)$ is isomorphic to singular cohomology with real coefficients (the dual of the singular chains of 12F, with real coefficients; Warner works with smooth singular simplices).

<a id="problem-12-31"></a>

**Problem 12.31 [Two proofs: $H^1_{dR}(S^1)\cong\mathbb R$] ★★**

- **(a) Traditional.** Show a closed $1$-form $\omega$ on $S^1$ is exact iff $\int_{S^1}\omega=0$: if the integral vanishes, $f(\theta)=\int_{1}^{e^{i\theta}}\omega$ along the arc is well defined and $df=\omega$. Conclude $\int_{S^1}:H^1_{dR}(S^1)\to\mathbb R$ is an isomorphism, with generator the class of the angular form of the [forms prerequisite](#prep-forms)(d).
- **(b) Categorical.** Cover $S^1$ by two open arcs $U,V$ with $U\cap V$ two arcs, as in 12.23(b). Use Mayer–Vietoris and 12.30(b) to get $0\to H^0(S^1)\to\mathbb R^2\to\mathbb R^2\to H^1(S^1)\to0$, and conclude $H^1_{dR}(S^1)\cong\mathbb R$. Identify the image of the connecting map on a function equal to $1$ on one component of $U\cap V$ and $0$ on the other.
- **(c) Compare.** Which proof names a generator? Show integration along loops defines $H^1_{dR}(M)\to\operatorname{Hom}(\pi_1(M,x),\mathbb R)$. Loops in $\pi_1$ are only continuous, so for closed $\omega$ define $\int_\gamma\omega$ for a continuous path $\gamma$ by choosing primitives of $\omega$ on coordinate balls (Poincaré lemma) along a Lebesgue subdivision of $[0,1]$, as in 12.4; prove invariance under endpoint-fixed homotopy on a grid, as in 12.5, and agreement with the [forms prerequisite](#prep-forms)(d) for smooth $\gamma$. Compare (b) with the computation of $\pi_1(S^1)$ in 12.23(b): same cover, same combinatorics, different functor. Which proof extends to $S^n$ and to the torus?

<a id="cited-theorems"></a>

# Cited theorems

These are the only results used without a proof or a guided Challenge in this book.

| Theorem | Used in | Reference |
|---|---|---|
| Zorn's lemma (equivalent to the axiom of choice) | Toolkit conventions; maximal ideals, ultrafilters, injectives | Any set theory text |
| Fundamental theorem of algebra | [Nullstellensatz prerequisite](#prep-nullstellensatz)(b); 12.2(c) | Any complex analysis text, e.g. Ahlfors, *Complex Analysis* |
| Nullstellensatz over an arbitrary algebraically closed field | [Nullstellensatz prerequisite](#prep-nullstellensatz)(d); the comparison in 5.8(d) needs only $k=\mathbb C$, which is proved | Atiyah–Macdonald, Ch. 5, 7 |
| Freyd–Mitchell embedding theorem | 6.6(d) | Weibel, 1.6 |
| Mac Lane's coherence theorem with units | Chapter 8 (associators alone: 8.1(e)) | Mac Lane, *CWM* VII.2 |
| Compactly generated spaces are cartesian closed | 8.8(e), 8.9(d) | Strickland, *The category of CGWH spaces* |
| Sheaves on a basis extend uniquely; morphisms to affine schemes and ring maps; gluing morphisms | 12D, 12.10(c) (the sheaf property on basic opens is proved) | Vakil, *The Rising Sea*, Ch. 2, 4, 6 |
| Stone duality for infinite Boolean algebras | 12.18(e) (the representation theorem is proved) | Johnstone, *Stone Spaces*, II.4 |
| Hairy ball theorem | 12.29(e) | Milnor, *Topology from the Differentiable Viewpoint*, §5; proved by degree theory in the companion *Topology Through Problems, Volume II* |
| De Rham's theorem (comparison with singular cohomology) | 12.30(e) (the comparison with Čech cohomology of a good cover is proved) | Warner, Ch. 5 |

<a id="pattern-atlas"></a>

# Pattern atlas

The same argument appears in many places. Use this table to find the other instances of a proof you have just written.

| Pattern | Where it occurs |
|---|---|
| **Universal property via generators and relations** | T1, T2; free paths 1.5, 2.1; free modules ([prep](#prep-free)); tensor 3.3; $(R/I)\otimes N$ 3.4; coequalizers 4.3; induction 5.3, 5.4, 11.3; coends 9.5, 9.6, 11.5; van Kampen 12.4–12.6; Ext classes 10.5 |
| **Representability and Yoneda** | invariants as $\operatorname{Hom}(k,V)$ 3.1; tensor 3.3; Cayley 3.6; symmetry of tensor 3.7; functor of points 3.9; limits as representing objects 4.10; density 11.6; points of a Boolean algebra 12.18; characters as points 12.21 |
| **Adjunctions between posets (Galois connections)** | images and quantifiers 5.1; closure 5.6, 7.5; the Galois correspondence 5.8; ideals and varieties 5.8(d); Heyting implication 8.5; subgroups and coverings 12.25 |
| **Limits as compatible data** | pullbacks and pasting 4.4; invariants 4.6; Chinese remainder theorem 4.7; $p$-adic integers 4.8; sheaf condition 12.7; affine fiber products 12.10; Mayer–Vietoris 12.30(c) |
| **Colimits as gluing or identification** | $S^1$ as a coequalizer, $S^n$ as a pushout, attaching cells 4.2(e); coinvariants 4.6; stalks 9.4; localization 9.7; geometric realization 11.8(b); van Kampen 12.5, 12.23; $H_0$ 12.17 |
| **Adjoints preserve (co)limits, hence one-sided exactness** | 5.5, 6.3; abelianization fails on equalizers 5.5; Top is not cartesian closed 8.8; products with $[0,1]$ preserve quotients 8.9(b) |
| **Determined by a dense or generating part** | $\mathbb Q\subset\mathbb R$ 1.13; $\mathbb Z\to\mathbb Q$ 1.14; $\mathbb Z$ dense in $\mathbb Z_p$ 4.8; completion 5.9; checking on free modules 6.7; Yoneda density 11.6; Stone–Čech 12.15 |
| **Monads as algebraic theories** | monoids, $G$-sets, modules 7.2; closure 7.5; probability and convexity 7.6; compact Hausdorff spaces 12.14 |
| **Splitting and obstruction** | idempotents 1.16, 1.17; Maschke 6.4; characteristic two 1.18, 6.5, 10.7; $\operatorname{Ext}^1$ 10.5, 10.9; modular permutation modules 12.3 |
| **Duality and the double dual** | opposite category 1.10; $V\to V^{**}$ 2.4; dualizable objects 8.4; $\operatorname{Spec}$ 12D; finite Stone duality 12.18; Pontryagin duality 12.20; points of a manifold as characters 12.27 |
| **Functoriality as a theorem** | linearization 1.2; $\pi_0$ 2.9(b); singular homology 12.16(b); the fiber functor 12.22(a); the chain rule 12.28; de Rham cohomology 12.30 |
| **Geometric objects as modules** | representations as $k[G]$-modules 2.3; vector bundles as projective modules 12.29 |
| **Diagonal arguments** | Cantor, Russell, halting 3.10 |
| **Interchange laws** | horizontal composition 8.6; Eckmann–Hilton 8.7; double suspensions 8.9(c) |
| **Retractions, and functors applied to them** | split monos and epis 1.11, 1.16; Brouwer in dimension two 12.23(d) |
| **Homotopy as a quotient** | homotopy category and $\pi_0$ 2.9; path classes 2.8; chain homotopy 10.1, 10.2 |
| **Nerves and realization** | nerve (Chapter 9 exit); the bar resolution as a nerve 10.8(e); geometric realization and singular sets 11.8; singular chains 12.16 |
| **Composing adjunctions** | transitivity of induction 5.7; monads from adjunctions 7.1 |
| **Acyclic resolutions and dimension shifting** | the [dimension-shifting prerequisite](#prep-injective); 10.8(d); fine resolutions 12.30(e) |

<a id="notation-index"></a>

# Notation index

| Notation | Meaning | First appears |
|---|---|---|
| $gf$ | $g\circ f$, first $f$ then $g$ | Opening toolkit |
| $\mathcal C(A,B)$ | arrows from $A$ to $B$ | Definition 1.1 |
| $k[X]$ | linearization of a $G$-set; free vector space | 1.2 |
| $\mathcal C^{op}$ | opposite category | Definition 1.4 |
| $T^{-1}R$, $T^{-1}M$ | localization | [prep](#prep-localization), 5.3 |
| $BG$ | one-object category of a group | 2.3 |
| $V^*$, $\eta_V$ | dual space, double-dual map | 2.4 |
| $\operatorname{Fun}(\mathcal A,\mathcal B)$, $\operatorname{Nat}(F,G)$ | functor category, natural transformations | 2.5 |
| $D^n$, $S^{n-1}$ | closed unit disk, unit sphere | [background before 2.8](#prep-pasting) |
| $\Pi_1(X)$, $\pi_1(X,x)$ | fundamental groupoid and group | 2.8, [prep](#prep-homotopy) |
| $h\mathbf{Top}$, $\pi_0$ | homotopy category, path components | 2.9 |
| $(S\downarrow T)$ | comma category | Chapter 3 definitions |
| $1$, $!$, $A\times B$, $\langle f,g\rangle$ | terminal object, unique map to it, product, pairing | Chapter 3 definitions |
| $\operatorname{el}F$ | category of elements | 3.2 |
| $M\otimes_RN$ | tensor product | 3.3 |
| $y$ | Yoneda embedding | 3.5 |
| $V^G$, $V_G$ | invariants, coinvariants | 4.6 |
| $\Delta$, $\lim$, $\operatorname{colim}$ | diagonal (constant-diagram functor), limit, colimit | 4.10 |
| $L\dashv R$, $\eta$, $\varepsilon$ | adjunction, unit, counit | Chapter 5 definitions |
| $\operatorname{Ind}$, $\operatorname{Res}$, $\operatorname{Coind}$ | induction, restriction, coinduction | 5.4 |
| $L^H$, $\operatorname{Aut}(L/K)$ | fixed field, automorphism group | [prep](#prep-fields), 5.8 |
| $\operatorname{im}$, $\operatorname{coim}$, $\ker$, $\operatorname{coker}$ | image, coimage, kernel, cokernel | Chapter 6 definitions |
| $(T,\eta,\mu)$, $\mathcal C^T$ | monad, algebras | Chapter 7 definitions |
| $D(X)$ | finite probability distributions | 7.6 |
| $\alpha,\lambda,\rho,\sigma$ | associator, unitors, symmetry | Chapter 8 definitions |
| $\chi_V$, $\operatorname{tr}$ | character, trace | 8.3, 8.4 |
| $C(X,Z)$ | continuous maps with the compact-open topology | 8.8(d) |
| $\Sigma X$, $\Omega Y$, $[A,B]_*$ | reduced suspension, loop space, pointed homotopy classes | 8.9 |
| $F_x$ | stalk | 9.4 |
| $\int_a$, $\int^a$ | end, coend | 9.5 |
| $\Delta$, $[n]$ | simplex category, finite ordinals $\{0,\ldots,n\}$ | Chapter 9 exit |
| $\operatorname{Tor}_n$, $\operatorname{Ext}^n$, $H^n(G,-)$ | derived functors, group cohomology | Chapter 10 definitions, 10.8 |
| $EG$ | category with one arrow between any two elements of $G$ | 10.8(e) |
| $\operatorname{Lan}_J$, $\operatorname{Ran}_J$ | Kan extensions | Chapter 11 definitions |
| $\widehat A$ (presheaves) | presheaf category | 11.6 |
| $\Delta^n$, $\Delta^\bullet$ | standard simplex (defined in 12F), as a functor on $\Delta$ | 11.8 |
| $\operatorname{Sing}X$, $\lvert S\rvert$ | singular simplicial set, geometric realization | 11.8 |
| $\operatorname{Spec}A$, $D(f)$, $A_{\mathfrak p}$ | prime spectrum, basic open, local ring | 12D |
| $\beta X$, $\widehat A$ (ultrafilters) | ultrafilters, ultrafilters containing $A$ | 12.13 |
| $C_n(X)$, $H_n(X)$ | singular chains and homology | 12F |
| $\operatorname{At}B$, $S(B)$, $U_b$ | atoms, ultrafilters of a Boolean algebra, basic opens | 12.18 |
| $\widehat A$ (groups) | character group | [prep](#prep-characters) |
| $\deg$ | degree of a loop in $S^1$ | 12.23 |
| $\widetilde X$ | universal cover | [prep](#prep-universal-cover) |
| $\widetilde X\times_GS$ | covering with fiber $S$ | 12.24 |
| $N(H)$ | normalizer | 12.25 |
| $\Gamma(E)$ | sections of a vector bundle | [prep](#prep-vector-bundles) |
| $\Omega^k$, $H^k_{dR}$ | differential forms, de Rham cohomology | [prep](#prep-forms), 12.30 |
| $C^\infty_M$, $\mathfrak m_p$ | sheaf of smooth functions, germs vanishing at $p$ | 12.26 |
| $T_pM$, $TM$, $T_pf$ | tangent space, tangent bundle, derivative | 12.28 |
| $\check C^p(\mathcal U,\mathcal F)$, $\check H^p(\mathcal U,\mathcal F)$ | Čech cochains and cohomology of a cover | 12.30(e) |

## Further reading

- **Chapters 1–5, 11:** Leinster, *Basic Category Theory*; Riehl, *Category Theory in Context*.
- **Chapters 6, 10:** Weibel, *An Introduction to Homological Algebra*; Aluffi, *Algebra: Chapter 0*.
- **Chapter 7:** Mac Lane, *Categories for the Working Mathematician*, Ch. VI; Riehl, Ch. 5.
- **Chapter 8:** Etingof et al., *Tensor Categories*, Ch. 2.
- **Galois theory (5.8, 12H):** Stewart, *Galois Theory*; Borceux–Janelidze, *Galois Theories*.
- **12B, 12H:** Hatcher, *Algebraic Topology*, Ch. 1; Brown, *Topology and Groupoids*.
- **Algebraic topology (2.9, 8.9, 11.8, 12F):** the companion *Topology Through Problems, Volume II*; Hatcher, Ch. 2 and 4; Goerss–Jardine, *Simplicial Homotopy Theory*, Ch. I, for realization and singular sets.
- **12I:** Warner, *Foundations of Differentiable Manifolds and Lie Groups*, Ch. 1, 2, 4, 5; Bott–Tu, *Differential Forms in Algebraic Topology*, §1–5; Nestruev, *Smooth Manifolds and Observables*.
- **12C, 12D:** Vakil, *The Rising Sea*.
- **12E, 12G:** Johnstone, *Stone Spaces*.
- **12G (characters, Pontryagin duality, the finite Fourier transform):** Serre, *Linear Representations of Finite Groups*, Ch. 2–3; Terras, *Fourier Analysis on Finite Groups and Applications*.
