# *Category Theory Through Problems*: changes in v3 and solutions needed

v3 adds a short algebraic-topology thread. Nothing was renumbered, so every v2 problem number (and every reference from the analysis series) is still valid. The full development of algebraic topology now belongs to the companion *Topology Through Problems*, which is now two volumes: Volume I (general topology) and Volume II (algebraic topology), with outlines `Topology-Through-Problems-I-General-Topology-Outline-v2.md` and `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`. The CT book's forward references point to Volume II.

An independent review of v3 is planned: see `Category-Theory-Through-Problems-Review-Prompts-v3.md`. The solutions agent for the entries below is session B there.

## What changed

| Where | Change |
|---|---|
| Introduction | Roadmap lines for Chapters 2, 8, 10, 11 extended; **fifth running example: the circle**; algebraic topology row of the strand table updated |
| Reading routes | New **Algebraic topology** route |
| 2.9 (new) | [Transfer: the homotopy category and $\pi_0$] ★★ |
| 4.2(e) (new part) | $S^1$ as a coequalizer, $S^n$ as a pushout, attaching cells, the torus |
| 5.1(d) (new part) | $\pi_0\dashv$ discrete on locally path-connected spaces; failure for the topologist's sine curve |
| 8.9 (new) | [Transfer: suspension and loops] ★★★: $[\Sigma X,Y]_*\cong[X,\Omega Y]_*$, Eckmann–Hilton for double suspensions |
| 10.8(e) (new part) | The bar resolution is the chain complex of the nerve of $EG$; $H^n(G,k)$ from the nerve of $BG$ |
| 11.8 (new) | [Extension: geometric realization and singular sets] ★★★: $\lvert-\rvert\dashv\operatorname{Sing}$ as a left Kan extension |
| 12F introduction | Pointer to *Topology Through Problems* Part IV for homotopy invariance, excision, and the rest |
| 12.23(d) (new part) | Brouwer in dimension two by applying $\pi_1$ to a retraction |
| Back matter | Hairy ball reference now also points to the topology book; four Pattern atlas rows added or extended; notation index entries for $h\mathbf{Top}$, $\pi_0$, $\Sigma$, $\Omega$, $EG$, $\operatorname{Sing}$, $\lvert S\rvert$; further reading |

## Solutions entries still to be written (for the solutions agent)

Add these to `Category-Theory-Through-Problems-Hints-and-Solutions` (as v3), and add a line under the concordance: "v3: no renumbering; new problems 2.9, 8.9, 11.8; new parts 4.2(e), 5.1(d), 10.8(e), 12.23(d)."

- [ ] **2.9** (★★): all parts. Key points: stability of $\simeq$ under composition; $\pi_0$ factors through $h\mathbf{Top}$; the naturality square in (d) comes from $H$ restricted to $\gamma\times[0,1]$; (e) $\Pi_1$ is a functor from $h\mathbf{Top}$ to groupoids *with functors taken up to natural isomorphism*.
- [ ] **4.2(e)**: the continuous bijections onto $S^1$ and $S^n$; why the compact-to-Hausdorff lemma finishes.
- [ ] **5.1(d)**: path components open in locally path-connected spaces; the topologist's sine curve is connected with two path components.
- [ ] **8.9** (★★★): all parts. Key points: the quotient test plus 8.8(d) for (a); $-\times I$ preserves quotient maps because it is a left adjoint; the interchange law for the two loop coordinates.
- [ ] **10.8(e)**: $G^{n+1}$ as strings in $EG$; the initial object gives the contracting homotopy; equivariant functions on $G^{n+1}$ are functions on $G^n$.
- [ ] **11.8** (★★★): all parts. Key point: a cocone over the category of elements of $S$ is a natural transformation $S\Rightarrow\operatorname{Sing}X$.
- [ ] **12.23(d)**: $\pi_1(r)\pi_1(i)=1_{\mathbb Z}$ factors through $0$; the ray construction of $r$ and its continuity.

The v2 solutions file needs no other changes.
