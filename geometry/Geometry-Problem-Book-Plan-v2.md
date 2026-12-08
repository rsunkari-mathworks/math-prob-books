# A companion problem book on manifolds and geometry: planning notes

*Thoughts only, not a draft. Written to sit alongside* Category Theory Through Problems *without overlapping it.*

## 1. What the book is for

The reader is someone who once learned manifolds, or half-learned them, and wants the subject back at full rigor: an advanced undergraduate or a beginning graduate student, or a working mathematician returning to geometry. The goal is to rebuild the foundations properly, then reach real Riemannian geometry, using the problem-driven format of the category theory book.

It should **not** be a categorical book. Category theory appears only where it is the natural language (functoriality, bundles, cohomology, Lie correspondences). Most of geometry, especially the Riemannian part, is computation and estimates, and the book should say so honestly instead of dressing it up.

## 2. Standard of rigor

**Foundations follow Warner** (*Foundations of Differentiable Manifolds and Lie Groups*):

- a manifold is Hausdorff and second countable, with a maximal atlas;
- tangent vectors are derivations of germs, with Hadamard's lemma doing the work;
- partitions of unity are proved in full generality;
- vector fields, flows, and Frobenius are proved, not quoted;
- Lie groups get the exponential map and the closed-subgroup theorem;
- Stokes' theorem is proved for manifolds with boundary;
- de Rham's theorem is proved by sheaf-theoretic comparison;
- the Hodge theorem appears as an optional capstone.

**Riemannian geometry** follows do Carmo (*Riemannian Geometry*) and Lee (*Introduction to Riemannian Manifolds*) for content, with Warner's level of care about smoothness and global existence.

**Analysis prerequisites** are built as problems in the same style as the category theory book: inverse and implicit function theorems, existence and uniqueness for ODEs with smooth dependence on parameters, the change-of-variables formula, and differentiation under the integral sign. Each hard result is a **Challenge** problem, and anything that genuinely needs more (Sard's theorem in full generality, elliptic regularity for Hodge) is a **Theorem (cited)** with a reference.

## 3. Shape of the book

Four parts, about 14 chapters, with roughly 150–180 problems including prerequisites. The format matches the category theory book: a core proof path per chapter, ★ ratings, lettered parts, Two proofs problems where they're honest, and separate hints and solutions.

### Part I. Foundations (Warner, Ch. 1)

1. **Analysis toolkit.** Contraction mapping; inverse and implicit function theorems; rank theorem; ODE existence, uniqueness, and smooth dependence; bump functions; measure-zero sets and the easy case of Sard's theorem.
2. **Manifolds and smooth maps.** Maximal atlases; examples (spheres, projective spaces, matrix groups via regular values); quotients by free proper actions; smooth partitions of unity; embedding compact manifolds (easy Whitney).
3. **Tangent spaces and the derivative.** Three definitions, proved equivalent (reuses the Two proofs problem 12.28 from the CT book, here at more length); the tangent bundle; immersions, submersions, embeddings; submanifolds; transversality.
4. **Vector fields and flows.** Integral curves; flows of complete fields; the Lie bracket as a commutator of flows; Lie derivative; the Frobenius theorem (Challenge), with two proofs: via flows, and via forms.

### Part II. Lie groups (Warner, Ch. 3)

5. **Lie groups and Lie algebras.** Left-invariant fields; the exponential map; one-parameter subgroups; $\mathrm{Ad}$ and $\mathrm{ad}$; closed-subgroup theorem (Challenge); matrix groups worked in detail ($SO(3)$, $SU(2)$, the double cover).
6. **The Lie correspondence.** Subalgebras ↔ connected Lie subgroups (via Frobenius); homomorphisms of simply connected groups ↔ Lie algebra maps (via covering spaces). This is where a light categorical touch pays off: "Lie" is a functor, and the correspondence is an equivalence on simply connected groups. Homogeneous spaces $G/H$.

### Part III. Forms, integration, and cohomology (Warner, Ch. 2, 4, 5)

7. **Tensors and forms.** Multilinear algebra; tensor bundles; forms, $d$, interior product; Cartan's formula $\mathcal L_X=d\iota_X+\iota_Xd$.
8. **Orientation and integration.** Orientations; integration of top forms; manifolds with boundary; **Stokes' theorem**, with two proofs: via partitions of unity on half-spaces, and the classical vector-calculus versions as special cases (Green, Gauss, Kelvin–Stokes).
9. **De Rham cohomology.** Homotopy invariance; Mayer–Vietoris; compactly supported cohomology; Poincaré duality for compact orientable manifolds (Challenge); degree of a map; the hairy ball theorem proved properly.
10. **Sheaves and the de Rham theorem.** Fine resolutions, Čech cohomology, and the comparison with singular cohomology (Warner's Ch. 5 route). Optional: a guided Hodge theorem on the torus by Fourier series, with the general case cited.

### Part IV. Riemannian geometry (do Carmo / Lee)

11. **Metrics and connections.** Riemannian metrics (existence by partition of unity); the Levi-Civita connection (two proofs: Koszul formula, and Christoffel symbols in coordinates); parallel transport; geodesics as ODE solutions; the exponential map and normal coordinates.
12. **Geodesics and distance.** Gauss lemma; geodesics locally minimize; the metric space structure; **Hopf–Rinow** (complete, with proof).
13. **Curvature.** The Riemann tensor; sectional, Ricci, and scalar curvature; model spaces (sphere, Euclidean space, hyperbolic space) computed explicitly; Jacobi fields and conjugate points.
14. **Global theorems.** Gauss–Bonnet for surfaces (local version plus triangulation, with Euler characteristic connected back to de Rham); Bonnet–Myers; Cartan–Hadamard; Synge's theorem as a stretch capstone.

### Capstones (choose a few)

- **Surfaces in $\mathbb R^3$**, as a bridge for rusty readers: first and second fundamental forms, and Gauss's *Theorema Egregium* proved two ways (by computation, and as a consequence of the intrinsic curvature of Chapter 13).
- **Lie groups as Riemannian manifolds:** bi-invariant metrics, curvature of compact groups, and why $\pi_1$ of a compact semisimple group is finite (Bonnet–Myers).
- **Characteristic classes, lightly:** the Euler class of an oriented rank-2 bundle via connection forms, linking Gauss–Bonnet with de Rham.
- **Symplectic flavor:** Darboux's theorem via Moser's trick (a beautiful flow argument).

## 4. Where the category-theoretic thread appears (and where it doesn't)

| Topic | Categorical content worth naming | Keep it brief? |
|---|---|---|
| Chain rule, tangent bundle | Functoriality of $T$ | Yes, one problem |
| Bundles and sections | Sheaves of modules; Serre–Swan (cross-reference the CT book) | Yes |
| De Rham, Mayer–Vietoris, Poincaré duality | Functors, long exact sequences, sheaf cohomology | Moderate |
| Lie correspondence | An equivalence of categories | Moderate |
| Connections, parallel transport | A functor from the path groupoid to vector spaces | One remark |
| Curvature, comparison theorems | Essentially none | No categorical content; say so |

The **Two proofs** device stays honest here: in Riemannian geometry, the second proof is usually "coordinates versus invariant formalism", not "traditional versus categorical". That is still valuable: Koszul versus Christoffel, Stokes in general versus its classical special cases, *Theorema Egregium* by computation versus intrinsic curvature.

## 5. How it should relate to the existing book

- **Cross-references, not repetition.** Capstone 12I of the CT book (sheaf of smooth functions, three definitions of $T_pM$, Serre–Swan, de Rham via fine resolutions) is the overlap. The geometry book should cite it for readers who have it, and redo the essentials briefly for readers who don't.
- **Shared conventions.** The same ★ scale, labels (Core, Transfer, Two proofs, Prerequisite, Challenge, Theorem (cited)), and companion hints-and-solutions file. Use the same notation where the books overlap ($C^\infty_M$, $\mathfrak m_p$, $\Gamma(E)$, $\Omega^k$).
- **Independent reading order.** Neither book should require the other.

## 6. Decisions to make before drafting

1. **Depth of Lie theory.** Full Part II (as above) or a single chapter that only supports Riemannian homogeneous spaces?
2. **How far into Riemannian geometry.** Stop at Gauss–Bonnet and Hopf–Rinow, or go on to comparison geometry (Rauch, Toponogov) and Bochner-type theorems?
3. **Hodge theory.** Torus-only with Fourier series (fully provable), or the general statement as a cited capstone?
4. **The surfaces bridge.** Put classical surface theory at the start, as a warm-up for rusty readers, or at the end, as a capstone?
5. **Analysis prerequisites.** Proved in the book as Challenges (heavier, self-contained) or assumed from a named source (lighter)?

## 7. Practical note

At the CT book's density, this is a book of similar length (roughly 2,000–2,500 lines of markdown plus a solutions file of about 500 lines). Drafting it would go best chapter by chapter, in separate sessions, starting with Part I. Each session can end by checking problem numbering, links, and cited theorems, as was done for the CT book.
