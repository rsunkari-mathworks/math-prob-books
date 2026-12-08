# Real Analysis Revision: Arzelà–Ascoli, Compact-Open Topology and Next Steps

Nov 29, 2026 · @Rajesh

## The big picture

Everything still traces back to one axiom, **completeness of ℝ** (the least upper bound property). From it come the three pillars:

- **Connectedness** of intervals, which gives the intermediate value theorem.
- **Compactness** of closed bounded sets (Heine–Borel), which gives the extreme value theorem and uniform continuity.
- **Completeness** on its own, which gives the contraction mapping theorem, Baire, and the completeness of function spaces.

This session moved the compactness pillar into function spaces. Arzelà–Ascoli is total boundedness for families of functions. Every proof of it has the same shape: get control at finitely or countably many points, then use equicontinuity to spread that control to the whole space.

## Foundations from the first session

These results were proved in the first session and are used throughout what follows.

### Connectedness

- In ℝ, the connected sets are exactly the intervals. Both directions were proved: the maximal-interval/supremum argument, and cutting at a missing point.
- Bisection version: keep the half that still starts in A and ends in B, then trap the bad point with nested intervals. The IVT bisection proof is the same argument.
- In ℝ, connected = path-connected. In ℝⁿ (n > 1), path-connected ⇒ connected but not conversely (topologist's sine curve). For open sets in ℝⁿ they agree, via polygonal paths.
- Balls in any normed space are convex, hence path-connected, hence connected.
- A purely metric maximal-ball argument fails (ℚ, ℤ). It needs completeness, and the closure of an open ball must equal the closed ball. That is false in ℤ and true in normed and length spaces.

### Compactness

- In metric spaces: compact ⇔ sequentially compact ⇔ limit point compact.
- Sequentially compact ⇒ compact: Lebesgue number lemma plus total boundedness.
- **Compact ⇔ complete + totally bounded.** The converse is a diagonal argument over 1/n-balls: total boundedness gives a Cauchy subsequence, and completeness makes it converge.
- Heine–Borel in ℝⁿ: closed in complete ⇒ complete; bounded ⇒ totally bounded (cube grid, with the ε/2 trick for centres).
- Compactness ⇔ finite intersection property for closed sets. Completeness ⇔ Cantor's theorem (nested nonempty closed sets with diameters → 0 meet in one point). The FIP version fails in ℝ: \[n, ∞).

### Completeness and Baire

- C(X) with the sup norm (bounded continuous functions into a complete space) is complete. Only the codomain needs to be complete.
- **Baire category theorem:** in a complete metric space, a countable intersection of dense open sets is dense. Proof: nested balls, each closed ball of half radius sitting inside the previous open set. Openness is essential (contrast ℚ).
- Application: nowhere-differentiable continuous functions. Eₙ is closed (compare f\_k with f at the same point, then use continuity of f, not of f\_k) and nowhere dense (sawtooth perturbation via uniform continuity).

## This session: Arzelà–Ascoli

All four homework problems are done. Along the way we covered the general statement, the compact-open topology, and three different proofs.

### Homework results

| Problem | Result | Key point |
| --- | --- | --- |
| 1. fₙ(x) = xⁿ on \[0,1\] | Equicontinuity fails, only at x = 1 | Pointwise limit is discontinuous, so no subsequence converges uniformly. Each fₙ is uniformly continuous, but its δ shrinks to 0 as n grows. |
| 2. Totally bounded ⇒ equicontinuous | Done | Finite ε/3-net f₁, …, fₘ; the minimum of finitely many δᵢ; three-term estimate. |
| 3. Bounded + equicontinuous ⇒ uniformly convergent subsequence | Done via total boundedness; diagonal proof also studied | ℝ is complete, so totally bounded ⇒ relatively compact. |
| 4. \|fₙ′\| ≤ 1, fₙ(0) = 0 | Done | MVT: \|fₙ(x) − fₙ(y)\| ≤ \|x − y\|, so δ = ε. Boundedness: \|fₙ(x)\| ≤ x by MVT again. An integral of fₙ′ needs Lebesgue: a bounded derivative need not be Riemann integrable (Volterra). |

The three-term estimate behind Problem 2:

```latex
|f(x)-f(y)| \le |f(x)-f_i(x)| + |f_i(x)-f_i(y)| + |f_i(y)-f(y)| < \tfrac{\varepsilon}{3}+\tfrac{\varepsilon}{3}+\tfrac{\varepsilon}{3}
```

### Equicontinuity: the quantifier order

A family F is equicontinuous at a when one open set works for every function:

```latex
\forall \varepsilon>0\ \exists\, U \ni a \text{ open}\ \forall f\in\mathcal{F}:\ f(U)\subset B(f(a),\varepsilon)
```

Putting "for each f" before "there exists U" only says that each f is continuous at a. That was the first mistake today.

On a compact metric K, equicontinuity at each point upgrades to **uniform** equicontinuity (one δ for every f and every point). Take the open sets for ε/2, choose a finite subcover, and use a Lebesgue number. Two points in one U are within ε/2 + ε/2 of each other, which is why you start with ε/2.

### The statement in generality

- **K compact, Y metric:** if F ⊂ C(K, Y) is equicontinuous and **pointwise relatively compact** (for each x, the closure of {f(x) : f ∈ F} is compact), then F has compact closure in the sup metric.
- **Y complete:** pointwise relatively compact is the same as pointwise totally bounded, since complete + totally bounded + closed ⇒ compact.
- **Y not complete:** work in the completion Ŷ. Compactness doesn't depend on the ambient space, so it is enough to show the closure in C(K, Ŷ) lies in C(K, Y). Pointwise relative compactness is what supplies this. (Still to finish; see Next steps.)
- **X any space (Munkres Theorem 47.1):** use the topology of compact convergence. Equicontinuous + pointwise relatively compact ⇒ compact closure. The converse needs X locally compact Hausdorff.
- Y cannot be just a topological space: equicontinuity needs at least a uniform structure on Y.

### C(X, Y) and its topologies

- C(X, Y) makes sense as a set for any topological spaces X and Y.
- The **sup metric** d(f, g) = sup over x of d\_Y(f(x), g(x)) needs Y metric and the functions bounded (automatic when X is compact). It needs no vector-space structure.
- A **norm** needs a vector space: ||x + y|| ≤ ||x|| + ||y|| and ||λx|| = |λ| ||x|| use addition and scalars. So C(K, Y) is normed only when Y is normed, such as ℝ.
- **Compact convergence:** fₙ → f uniformly on every compact subset of X.
- **Compact-open topology (Munkres §46):** subbasis S(C, U) = {f : f(C) ⊂ U}, with C compact in X and U open in Y. For metric Y it equals the topology of compact convergence. For compact X it equals the sup-metric topology.

**Why compact-open = sup metric when X is compact.** Each topology is finer than the other, as with circles and squares in ℝ². A subbasis set is generally not equal to a ball.

1. **Every ball contains a basic set around f.** Cover X by the open sets f⁻¹(B(f(x), ε/2)) and take a finite subcover at x₁, …, xₙ. Let Cᵢ = f⁻¹ of the closed ball {d ≤ ε/2} around f(xᵢ), and Uᵢ = B(f(xᵢ), ε). Each Cᵢ is closed in compact X, hence compact; no Hausdorff needed. The **intersection** of the S(Cᵢ, Uᵢ) contains f and lies inside B(f, 3ε).
2. **Every S(C, U) is open in the sup metric.** For f ∈ S(C, U), f(C) is compact, so some ε-neighbourhood of f(C) lies in U. Then B(f, ε) ⊂ S(C, U).

Mistakes to remember: a **union** of subbasis sets doesn't give this; you need the intersection. Using only the sets S(X, U) gives a coarser topology. In step 1, use the closed ball {d ≤ r}, which is closed because d(·, y) is continuous. This is the fact that makes metric spaces regular; no separate regularity theorem is needed.

### The ε-neighbourhood lemma and the Lebesgue lemma

Step 2 needs: A compact in a metric space Y, U open, A ⊂ U ⇒ some ε-neighbourhood of A lies in U (Munkres Exercise 27.2). The usual Lebesgue lemma on f(C) does **not** give this. It only controls subsets of f(C), while the ball B(f(x), ε) in Y contains points outside f(C). Halving δ doesn't fix that.

**Doubled-radius proof:** cover A by balls B(yᵢ, rᵢ) whose doubles B(yᵢ, 2rᵢ) lie in U (or in some U\_z of a cover). Take a finite subcover and ε = min rᵢ.

```latex
B(a,\varepsilon) \subset B(y_i, r_i+\varepsilon) \subset B(y_i, 2r_i) \subset U_{z_i}
```

| Proof | What it uses | Generalises to |
| --- | --- | --- |
| Doubled radius (yours) | Balls and the triangle inequality only | **Uniform spaces:** for each entourage W there is V with V ∘ V ⊂ W |
| Distance function d(·, Y∖U) | A real-valued metric; positive minimum on compact A | One open U only; trivial case Y∖U = ∅ handled separately |
| Munkres Lemma 27.5: average (1/n) Σ d(x, Cᵢ) | A finite subcover; continuity of the average | Many cover sets; same trivial case (X itself in the cover) |
| Sequences, by contradiction | Compact ⇔ sequentially compact | Metric or first countable spaces only |

With A = Y, the ambient version gives back the usual lemma. The doubled-radius proof is the one to keep: it is the most general and has the same shape as the Ascoli proofs.

### Three proofs of Arzelà–Ascoli

|  | Total boundedness (Munkres Thm 45.4; yours) | Diagonal (Royden) | Tychonoff (Munkres Thm 47.1) |
| --- | --- | --- | --- |
| Proves | F is totally bounded | Sequential compactness, directly | Closure is compact, for any X |
| Key move | Finite grid of centres xᵢ in K, finite cover of each {f(xᵢ)}, one representative f per pattern of balls | Nested subsequences over a countable dense set, then the diagonal | Compactness of ∏ C\_x in the pointwise topology, upgraded by equicontinuity |
| Needs on K | Compact | Compact and separable | Nothing (compact convergence topology) |
| Finishes with | Complete + totally bounded ⇒ compact | Completeness of ℝ, for a uniformly Cauchy sequence | Lemmas A and B (below) |

**Your proof (total boundedness).** Uniform equicontinuity gives finitely many centres x₁, …, xₘ whose open sets cover K. Cover each set {f(xᵢ) : f ∈ F} by finitely many small balls; you cover only the values at the centres, not the image of each whole open set. Each f picks one ball per centre, and there are finitely many such patterns. Choosing one representative for each pattern that occurs gives a finite net. This works for any compact K and metric Y; the completeness step is the part that needs Y complete.

**The diagonal proof.**

1. A compact metric K is separable: the union of finite 1/m-nets is a countable dense set D = {x₁, x₂, …}. Density: if B(y, 1/m) ⊂ O, then y lies in some net ball B(x\_p, 1/m), so x\_p ∈ O.
2. Choose subsequences S₁ ⊃ S₂ ⊃ … with S\_j converging at x\_j. Write S\_j = (f\_{n(j,1)}, f\_{n(j,2)}, …). Define the function g\_k = f\_{n(k,k)}. It is a genuine subsequence because n(k+1, k+1) ≥ n(k, k+1) > n(k, k). Its tail is a subsequence of every S\_j, so (g\_k) converges at every point of D. This step uses only pointwise boundedness.
3. Uniform δ from equicontinuity; finitely many points of D whose δ-balls cover K; the ε/3 estimate shows (g\_k) is uniformly Cauchy. This step is the only place equicontinuity is used.

**The Tychonoff proof.** Tychonoff: any product of compact spaces is compact (Munkres §37; equivalent to the axiom of choice). A function X → Y is a point of Y^X = ∏ Y, and the product topology is pointwise convergence.

1. Each C\_x = closure of {f(x) : f ∈ F} is compact, so F lies in the compact space ∏ C\_x. Its pointwise closure G is compact.
2. **Lemma A:** the pointwise closure of an equicontinuous family is equicontinuous. So G ⊂ C(X, Y).
3. **Lemma B:** on an equicontinuous family, the pointwise and compact-convergence topologies agree. So G is compact in the topology you care about, and the closure of F is a closed subset of G.

**The common thread.** Step 2 of the diagonal proof is a countable Tychonoff: it is exactly the proof that ∏ over j ∈ ℕ of \[−M, M\] is sequentially compact. Step 3 is Lemma B done by hand. Your notes' proof of complete + totally bounded ⇒ compact uses the same diagonal over 1/n-balls, so Munkres 45.4 hides the diagonal inside that theorem.

### Separability, countability, sequences

- **Separable:** has a countable dense subset. **Second countable:** has a countable base. **First countable:** has a countable local base at each point.
- Second countable ⇒ separable always. The converse fails (Sorgenfrey line). In metric spaces, separable ⇔ second countable ⇔ Lindelöf.
- Every totally bounded metric space is separable.
- Sequences describe the topology in first countable spaces. Metric spaces are first countable (balls of radius 1/n). In general you need nets.
- C(K, Y) with the sup metric is metric, so sequences suffice. The topology of compact convergence on general X is not first countable; you need nets, or an assumption such as X locally compact and σ-compact.

## Carried forward, not yet started

These topics from the first plan haven't been covered yet. Baire in functional analysis is the main one.

### Baire in functional analysis

- **Uniform boundedness principle (Banach–Steinhaus):** a pointwise bounded family of bounded operators on a Banach space is uniformly bounded. Application: a continuous function whose Fourier series diverges at a point.
- **Link to today:** for a family of linear maps, uniformly bounded ⇔ equicontinuous. So the uniform boundedness principle says that pointwise bounded ⇒ equicontinuous. Compare Ascoli, where equicontinuity is a hypothesis.
- **Open mapping theorem** and **closed graph theorem.**
- An infinite-dimensional Banach space has no countable Hamel basis.
- A pointwise limit of continuous functions is continuous on a dense set (in fact on a residual set).

### Compactness in function spaces

- **Riesz's lemma:** the closed unit ball of a normed space is compact only in finite dimensions. This is why closed and bounded isn't enough in C(K), and why Ascoli needs equicontinuity.

### Completeness tools

- **Contraction mapping theorem** and Picard–Lindelöf (existence and uniqueness for ODEs). Contrast with Peano, which gives existence without uniqueness, via Ascoli.
- Completion of a metric space, and how ℝ arises from ℚ. Today's non-complete-Y case uses the completion Ŷ.

## Next steps

The immediate next step is to finish general Ascoli: first the non-complete case, then the Tychonoff route. After that, Peano's theorem applies it, and the uniform boundedness principle starts the Baire/functional-analysis block.

1. **Finish the non-complete Y case.** Show that the closure of F in C(K, Ŷ) lies in C(K, Y), using pointwise relative compactness in Y. This was left open today.
2. **The Tychonoff route.** Prove Lemma A and Lemma B yourself; both are ε/3 arguments. Then read the proof of Munkres Theorem 47.1 and compare it with your total-boundedness proof (Theorem 45.4).
   - Lemma B, compact X: closeness at finitely many centres plus equicontinuity gives uniform closeness. Then try general X with compact convergence.
   - Check where the converse (compact closure ⇒ equicontinuous) needs X locally compact Hausdorff.
3. **Non-compact X.** Exhaust a σ-compact, locally compact X (such as ℝ or an open subset of ℂ) by compact sets K₁ ⊂ K₂ ⊂ …. Apply Ascoli on each and diagonalise again. This is the route to Montel's theorem in complex analysis.
4. **Uniform spaces.** Restate uniform continuity, equicontinuity and your doubled-radius Lebesgue proof with entourages (V ∘ V ⊂ W). This is the natural setting where the metric on Y can be dropped.
5. **Peano's existence theorem.** Euler polygons are bounded and equicontinuous; Ascoli gives a convergent subsequence, and its limit solves the ODE. Then contrast it with Picard–Lindelöf.
6. **Uniform boundedness principle from Baire,** then open mapping and closed graph.
7. **Riesz's lemma,** to see why Ascoli is needed at all in infinite dimensions.

## Open exercises and reading

### Exercises

- [ ] Arzelà–Ascoli with Y not complete: the closure in C(K, Ŷ) lies in C(K, Y).
- [ ] Lemma A: the pointwise closure of an equicontinuous family is equicontinuous.
- [ ] Lemma B: on an equicontinuous family, pointwise convergence = compact convergence.
- [ ] Show that the diagonal argument proves ∏ over j ∈ ℕ of \[−M, M\] is sequentially compact (countable Tychonoff).
- [ ] Munkres Exercise 27.2: A compact, U open, A ⊂ U ⇒ some ε-neighbourhood of A lies in U. Give the uniform-space version.
- [ ] Ascoli on ℝ (compact convergence) via exhaustion by compacts and a diagonal.
- [ ] Prove Peano's existence theorem.
- [ ] Prove the uniform boundedness principle from Baire.
- [ ] Show that in a length space, the closure of an open ball is the closed ball.
- [ ] Prove Cantor's intersection theorem, and show it implies completeness.

### Reading

| Source | Sections | For |
| --- | --- | --- |
| Munkres, *Topology* | §27 (Lemma 27.5, Ex. 27.2) | Lebesgue lemma and ε-neighbourhoods |
| Munkres | §37 | Tychonoff's theorem |
| Munkres | §45 (Thm 45.4) | Ascoli via total boundedness (your proof) |
| Munkres | §46 | Pointwise and compact convergence, compact-open topology |
| Munkres | §47 (Thm 47.1) | General Ascoli via Tychonoff |
| Munkres | Ch. 8 (§48–49) | Baire spaces, nowhere-differentiable functions |
| Royden | Metric spaces and Baire category chapters | Diagonal proof of Ascoli |
| Kreyszig, or Rudin *Real and Complex Analysis* | Banach-space chapters | Uniform boundedness, open mapping, closed graph |
