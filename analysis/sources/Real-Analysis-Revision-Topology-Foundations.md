# Real Analysis Revision: Topology Foundations and Next Steps

## The big picture

Everything traces back to one axiom: **completeness of R** (the least upper bound property). From it come the three pillars:

- **Connectedness** of intervals, which gives the intermediate value theorem.
- **Compactness** of closed bounded sets (Heine–Borel), which gives the extreme value theorem and uniform continuity.
- **Completeness** on its own, which gives the contraction mapping theorem, Baire, and the completeness of function spaces.

Elementary bisection proofs are these same arguments made concrete: halving plays the role of total boundedness, and nested intervals play the role of completeness.

## What we covered

### Connectedness

- In R, the connected sets are exactly the intervals (of any type). Both directions were proved: the maximal-interval/supremum argument, and cutting at a missing point.
- The bisection version: keep the half that still starts in A and ends in B, then trap the bad point with nested intervals. The IVT bisection proof is the same argument in disguise.
- In R, connected is the same as path-connected. In R^n (n > 1), path-connected implies connected but not conversely (topologist's sine curve). For open sets in R^n they agree, via polygonal paths.
- Balls are connected in any normed space because they are convex, hence path-connected, and \[0,1\] is connected.
- Lesson from the maximal-ball attempt: a purely metric argument fails (Q, Z). It needs completeness, and the closure of an open ball must equal the closed ball (false in Z; true in normed and length spaces).

### Compactness

- In metric spaces: compact ⇔ sequentially compact ⇔ limit point compact.
- Sequentially compact ⇒ compact: Lebesgue number lemma plus total boundedness.
- **Compact ⇔ complete + totally bounded.** The converse uses the diagonal argument with 1/n-balls: total boundedness gives a Cauchy subsequence, and completeness makes it converge.
- Heine–Borel in R^n: closed in complete ⇒ complete; bounded ⇒ totally bounded (cube grid, with the ε/2 trick for centres).
- Intersection properties: compactness ⇔ finite intersection property for closed sets. Completeness ⇔ Cantor's theorem (nested nonempty closed sets with diameters → 0 meet in one point). Counterexample to the FIP version in R: \[n, ∞).

### Completeness and Baire

- C(X) with the sup norm (bounded continuous functions into a complete space) is complete. Only the codomain needs to be complete.
- **Baire category theorem:** in a complete metric space, a countable intersection of dense open sets is dense. Proof: nested balls, each closed ball of half radius sitting inside the previous open set. Openness is essential (contrast with Q).
- Application proved: nowhere-differentiable continuous functions. E\_n is closed (compare f\_k with f at the same point, then use continuity of f, not of f\_k) and nowhere dense (sawtooth perturbation via uniform continuity).

## Next steps

### 1. Baire in functional analysis

- **Uniform boundedness principle** (Banach–Steinhaus): a pointwise bounded family of bounded operators on a Banach space is uniformly bounded. Application: a continuous function whose Fourier series diverges at a point.
- **Open mapping theorem** and **closed graph theorem.**
- A Banach space of infinite dimension has no countable Hamel basis.
- A pointwise limit of continuous functions is continuous on a dense set.

### 2. Compactness in function spaces

- **Arzelà–Ascoli:** a subset of C(K) is relatively compact ⇔ it is bounded and equicontinuous. This is total boundedness in function-space form, and it is where equicontinuity genuinely enters.
- Riesz's lemma: the closed unit ball is compact only in finite dimensions.

### Recommended next focus: equicontinuity and Arzelà–Ascoli

This is the immediate next step. It reuses total boundedness and the diagonal argument, now in a function space.

- **Setting:** C(K) = continuous real-valued functions on a compact metric space K, with the sup norm (complete, as covered above).
- **Equicontinuity:** for every ε there is one δ that works for every function in the family at once.
- **Arzelà–Ascoli:** a family in C(K) has compact closure ⇔ it is bounded and equicontinuous. Closed and bounded alone is not enough in C(K).
- **Why it works:** a single δ lets a finite grid of points in K control every function everywhere. That makes the family totally bounded; completeness of C(K) finishes it.
- **Where it is used:**
  - Peano's existence theorem for ODEs: approximate solutions are equicontinuous, so a subsequence converges to a solution.
  - Linear operators: for a family of linear maps, uniformly bounded ⇔ equicontinuous, so the uniform boundedness principle is an equicontinuity statement.
  - The trap from the E\_n proof: a δ chosen separately for each f\_k would have needed equicontinuity.
- **Plan:** (1) prove Arzelà–Ascoli yourself via a countable dense set plus the diagonal argument; (2) find a bounded sequence in C\[0,1\] with no convergent subsequence, such as f\_n(x) = x^n; (3) prove Peano's theorem; (4) read Munkres Section 45 to compare.

### 3. Completeness tools

- **Contraction mapping theorem** and Picard–Lindelöf (existence of ODE solutions).
- Completion of a metric space, and how R arises from Q.

### 4. Further reading

- Munkres, Chapter 7 (complete metric spaces, Ascoli) and Chapter 8 (Baire spaces).
- Royden, the chapters on metric spaces and Baire category.
- A functional analysis text (for example Kreyszig or Rudin's *Real and Complex Analysis*) for the Banach-space applications.

## Open exercises

1. Prove the uniform boundedness principle from Baire.
2. Prove Arzelà–Ascoli using the diagonal argument.
3. Show that in a length space, the closure of an open ball is the closed ball.
4. Prove Cantor's intersection theorem, and show it implies completeness.

## Homework for next session: Arzelà–Ascoli

Work these before the next session, roughly easiest to hardest. Problem 3 is the core.

- [ ] **1. Warm-up.** f\_n(x) = x^n on \[0,1\] is bounded in C\[0,1\] but has no uniformly convergent subsequence. Which hypothesis of Arzelà–Ascoli fails, and where exactly in \[0,1\]?
- [ ] **2. Easy direction.** If a family in C(K) is totally bounded, it is equicontinuous. Hint: take a finite ε-net of functions, each uniformly continuous.
- [ ] **3. Main theorem.** A bounded, equicontinuous sequence in C(K) has a uniformly convergent subsequence. Outline: take a countable dense set in K, use the diagonal argument to get convergence on it, then use equicontinuity to spread convergence to all of K.
- [ ] **4. Stretch.** If each f\_n is differentiable on \[0,1\] with |f\_n′| ≤ 1 and f\_n(0) = 0, then (f\_n) has a uniformly convergent subsequence. Why?
