# *Topology Through Problems, Volume I: General Topology*: ledger (v1)

*The shared memory between agent sessions. Every drafting, editing and errata agent reads this file first and returns an updated copy before finishing. Keep the file name; the updated copy replaces the previous one. Do not delete rows: mark them as moved or removed, with a reason.*

**Last updated by:** Session I-6 (drafting, Chapter 13. Locally compact Hausdorff spaces), 2026-12-08. Chapter file: `chapters/Topology-Through-Problems-I-Ch13-v1.md`; notes (solutions-needed list, exports, outline changes, open questions, checks): `notes/Topology-Through-Problems-I-Ch13-Notes-v1.md`. Problems 13.1–13.6 keep the outline's numbers, labels and stars; Exit 13 added (anchor `exit-13`); a Worked example after the Definitions, Bridges before 13.2, 13.4 and 13.6, and a Worked example before 13.5. Exports drafted: E3 (13.1(c), 13.3), E5 (13.4, stronger: $\sum h_i\le1$ on $X$), E7 (13.2(a), 13.1(b), stronger), E8 (13.5(a), (b) for $\mathbb R^d$, (c) for $\mathbb C$). 13.6(d) corrected ("nonempty"). No Theorem (cited). Forward references from Chapters 11–12 delivered: 11.7(a), 11.3(c), 12.5(c), 12.5(e). Changes in §9 (rows I-6), questions in §12. Previous: Session I-5 (drafting, Chapter 12. Metrization and paracompactness), 2026-12-08. Chapter file: `chapters/Topology-Through-Problems-I-Ch12-v1.md`; notes (solutions-needed list, outline changes, open questions, checks): `notes/Topology-Through-Problems-I-Ch12-Notes-v1.md`. Problems 12.1–12.6 keep the outline's numbers and labels; Exit 12 added (anchor `exit-12`); Bridges before 12.2, 12.5 and 12.6, and a Worked example. Export E6 drafted: 12.2 (Urysohn metrization, with the stronger characterization 12.2(d)) and 12.3(a) (compact Hausdorff metrizable ⇔ second countable). One cited theorem added beyond the outline's table: the Smirnov metrization theorem (Exit 12(b); the outline's Exit asks for it to be stated); see §9, §12, §13. Changes in §9 (rows I-5), questions in §12. Previous: Session I-4 (drafting, Chapter 11. Separation axioms and Urysohn's lemma), 2026-12-08. Chapter file: `chapters/Topology-Through-Problems-I-Ch11-v1.md`; notes (solutions-needed list, outline changes, open questions, checks): `notes/Topology-Through-Problems-I-Ch11-Notes-v1.md`. Problems 11.1–11.8 keep the outline's numbers; one unnumbered prerequisite problem (`prep-uniform-limits`) and Exit 11 added. Exports E1 (11.2(a), (b)), E2 (11.4) and E4 (11.6(b), (c)) drafted, in forms stronger than required (§3). Changes in §9 (rows I-4), questions in §12. Previous: Second author-decisions session for Parts I–II, 2026-12-08: the author's answers to the three open questions of the errata pass applied (choice tags: no new tags, the 8.8 lead tag kept; 11.8(b) to be drafted as a second proof through normality, compared with 3.9(e); 5.5 lowered to ★★). Part file updated in place (5.5 header; one clause in 3.9(e)); outline §5 (3.9, 11.8(b)), the outline's NF star table and outline §11 item 7 updated; no solutions file needed a change; no renumbering; no export statement changed. Report: `notes/Topology-Through-Problems-I-Part1-2-Author-Decisions-2-Report-v1.md`; answers in §12, changes in §9. Previous: Errata session for Parts I–II, 2026-12-08: the errata of solutions batches S1–S4 verified and applied (six accepted, none rejected; S3-1 accepted in a sharpened wording). Part file corrected in place; solutions files S1, S3 and S4 brought into agreement; no renumbering; no export statement changed. Report: `notes/Topology-Through-Problems-I-Errata-Report-Parts-v1.md`; log in §11, changes in §9. Previous: Session I-3D (the author's decisions on the open questions for Parts I–II applied), 2026-12-08. Report: `notes/Topology-Through-Problems-I-Part1-2-Author-Decisions-Report-v1.md`; the part file was updated in place; the author's answers are in §12, the changes in §9, and the instructions for final assembly in §13. Previous: Session I-3 (editor, Parts I–II: toolkit and Chapters 1–10), 2026-12-08. Merged part file: `parts/Topology-Through-Problems-I-Part1-2-v1.md`; editor's report: `notes/Topology-Through-Problems-I-Part1-2-Editor-Report-v1.md`; first exports table: `Topology-I-Exports-v1.md`. Previous: Session I-2 (Part II, Chapters 4–10, drafting from *Nets and Filters* v2), 2026-12-08; Session I-1 (toolkit and Chapters 1–3, drafting), 2026-12-08

## 0. Standing instructions from the author (every session reads and follows these)

**The author's standing preference** (2026-12-08, verbatim): "I want a thorough, clear, precise book that highlights cross-connections. Do not cut material that illustrates an application of a concept, a different viewpoint, or a cross-connection."

In practice, for every drafting, editing, solutions, errata and assembly session:

- When removing duplication, keep the richer version and replace the other with a pointer (a "recall" or "compare" with a link); do not delete the richer one.
- Add cross-references and short connection remarks where they help the reader: back to earlier chapters, forward to later chapters, to Volume II and to the analysis series.
- Never shorten a guided proof, an example or a remark merely for brevity.

**Settled conventions** (author's decisions of 2026-12-08; details in §12):

- **Defined terms are set in bold at the point of definition**, in both Parts I–II (the *Nets and Filters* style); later parts should follow it so that the book is uniform (I-3D's reading of the decision). Italics are for emphasis, for recalled terms, and for alternative names.
- **The empty space is connected** (Munkres). Components and path components are nonempty; $\pi_0(\varnothing)=\varnothing$.
- **Exits:** both shapes are kept. Part I's exits are multi-part problems (★★); Part II's are one-line exits (★) after the *Nets and Filters* Checkpoints, and each names at least one connection back to Part I or forward to Part III, Volume II or the analysis series.
- **Core proof paths list every Core-labelled problem of the chapter**, with a live link and one sentence on what it proves and what depends on it (decided for Part II's six missing problems; Part I already did this, and later parts should too).
- **Layout for final assembly (I-19):** see §13 (part headings; "Why nets and filters" as the Part II opening page).
- **Choice tags on assumed objects** (author, 2026-12-08: "We don't need to add Choice tag unless you think it helps"): tag a use of choice where a problem makes it or applies a choice-using result; do **not** add tags to leads or statements that merely assume a given object (8.7(b), the nonprincipal points of 9B, the Bridge before 8.6). The one existing lead tag, on 8.8, stays because it helps: it says that only the existence of $\mathcal U$ uses choice (through 8.3(b)) and that 8.8(a)–(d) are choice-free once $\mathcal U$ is given, which 10.7's proof ledger needs. Later parts add a lead tag of this kind only where it tells the reader something of that sort.
- **Multiple expositions are welcome** (author, 2026-12-08: "Multiple expositions of the same thing is very instructive!"). When a later problem reproves an earlier result by another route, write it as a second proof and compare the two; do not cut either. First application: 11.8(b) is a second proof of 3.9(e) (§12).

## 1. Status by chapter

| Chapter | Drafted | Edited (part pass) | Solutions written | Errata applied |
|---|---|---|---|---|
| Toolkit | drafted (I-1) | edited (I-3) | batch S1 | applied (errata session, Parts I–II) |
| 1 | drafted (I-1) | edited (I-3) | batch S1 | applied (errata session, Parts I–II) |
| 2 | drafted (I-1) | edited (I-3) | batch S1 | applied (errata session, Parts I–II) |
| 3 | drafted (I-1) | edited (I-3) | batch S1 | applied (errata session, Parts I–II) |
| 4 | drafted (I-2) | edited (I-3) | batch S2 | applied (errata session, Parts I–II) |
| 5 | drafted (I-2) | edited (I-3) | batch S2 | applied (errata session, Parts I–II) |
| 6 | drafted (I-2) | edited (I-3) | batch S2 | applied (errata session, Parts I–II) |
| 7 | drafted (I-2) | edited (I-3) | batch S3 | applied (errata session, Parts I–II) |
| 8 | drafted (I-2) | edited (I-3) | batch S3 | applied (errata session, Parts I–II) |
| 9 | drafted (I-2) | edited (I-3) | batch S4 | applied (errata session, Parts I–II) |
| 10 | drafted (I-2) | edited (I-3) | batch S4 | applied (errata session, Parts I–II) |
| 11 | drafted (I-4) | | | |
| 12 | drafted (I-5) | | | |
| 13 | drafted (I-6) | | | |
| 14 | | | | |
| 15 | | | | |
| 16 | | | | |

## 2. Problem register

Pre-filled from the outline with status *planned*. Prerequisite problems appear at the end; move each to its place when drafted. Status values: planned, drafted, edited, reviewed.

| Number | Anchor | Label: title | ★ | One-line statement | Status |
|---|---|---|---|---|---|
| T1 | toolkit-t1 | A first use of Zorn's lemma | ★ | Every vector space has a basis (Zorn); empty chain; independent sets extend, spanning sets contain bases | edited |
| T2 | toolkit-t2 | Countable unions and where choice enters | ★ | Countable union of countable sets is countable; the choice is a sequence of enumerations (countable choice) | edited |
| T3 | toolkit-t3 | The first uncountable ordinal | ★★ | Successors, no infinite descent; construct $[0,\omega_1)$; countable subsets bounded with suprema; $[0,\omega_1]$ | edited |
| 1.1 | problem-1-1 | Core: bases and subbases | ★ | Basis criterion; subbases; comparing topologies (discs/squares, Sorgenfrey line defined); metric balls and metric subspaces | edited |
| 1.2 | problem-1-2 | Core: closure, interior, boundary | ★ | Closure via neighborhoods; interior, boundary; closure of unions/intersections; dense sets | edited |
| 1.3 | problem-1-3 | Core: continuity in five forms | ★ | Five equivalent forms; $[0,1)\to S^1$ not a homeomorphism; pasting lemma | edited |
| 1.4 | problem-1-4 | Transfer: closed balls and closures of open balls | ★★ | $\overline{B(x,r)}\subseteq\overline B(x,r)$, equality in normed spaces, strict examples; equivalent metrics ($\min(d,1)$, arctan) | edited |
| 1.5 | problem-1-5 | Core: order topologies | ★ | Order topology (subbasis of rays) is Hausdorff; well-ordered case; $\mathbb R$; initial segments are subspaces | edited |
| 1.6 | problem-1-6 | Core: T1 and Hausdorff | ★ | Unique limits; finite T1 is discrete; cofinite T1 not Hausdorff; Hausdorff iff diagonal closed | edited |
| Exit 1 | exit-1 | What a continuous bijection preserves | ★★ | Finer/coarser transport of properties; non-topological metric properties | edited |
| 2.1 | problem-2-1 | Core: initial topologies | ★★ | Initial topology, subbasis; universal property (E12); transitivity; subspace/product/embedding; sequence convergence | edited |
| 2.2 | problem-2-2 | Core: products | ★ | Finite-coordinate basis; projections open, not closed; maps into products; box topology fails; Hausdorff products; closure of products (choice) | edited |
| 2.3 | problem-2-3 | Core: final topologies and quotients | ★★ | Final topology and universal property; quotient maps, saturation; open/closed surjections; composites, restrictions; disjoint unions | edited |
| 2.4 | problem-2-4 | Transfer: quotients that misbehave | ★★ | $\mathbb R/\mathbb Q$ indiscrete; line with two origins; $q\times1$ for open $q$; Challenge: $q\times1_{\mathbb Q}$ not quotient | edited |
| 2.5 | problem-2-5 | Core: gluing as a pushout | ★★ | Adjunction space classes, closed/open embeddings; pushout property; two intervals glue to $[0,2]$ | edited |
| Exit 2 | exit-2 | Initial for maps in, final for maps out | ★★ | Limits get initial, colimits final topologies; equalizers, coequalizers | edited |
| 3.1 | problem-3-1 | Core: connectedness | ★ | Images, closures, unions; arbitrary products (choice; empty factor gives the empty, connected product, I-3D); intervals; IVT | edited |
| 3.2 | problem-3-2 | Core: components and path components | ★★ | Components closed; sine curve; locally path-connected ⇒ components = path components, open (E13); $\pi_0$ functor; (d) asks for $\pi_0(\varnothing)$, $\pi_0(\{p\})$ (I-3D) | edited |
| 3.3 | problem-3-3 | Application: polygonal paths | ★ | Open connected subsets of normed spaces are polygonally path-connected (E13); axis-parallel version; hypotheses needed | edited |
| 3.4 | problem-3-4 | Core: compactness basics | ★ | Closed/image/Hausdorff facts with choice-free separation lemma; $y\in O\subseteq\overline O\subseteq V$; compact→Hausdorff bijection is homeo; EVT | edited |
| 3.5 | problem-3-5 | Core: the tube lemma, finite products, Heine–Borel | ★★ | Tube lemma; $X\times K$ compact; $[0,1]$ compact; Heine–Borel | edited |
| 3.6 | problem-3-6 | Core: compactness in metric spaces | ★★★ | Lebesgue number; uniform continuity; compact ⇔ seq. compact ⇔ complete + totally bounded, choices named; contrast 7.8, 9.10 | edited |
| 3.7 | problem-3-7 | Core: countability axioms | ★★ | Second countable ⇒ separable, Lindelöf; equivalence for metric spaces; Sorgenfrey line | edited |
| 3.8 | problem-3-8 | Application: recognizing quotients by compactness | ★★ | $[0,1]/\{0\sim1\}\cong S^1$; $D^n/S^{n-1}\cong S^n$ for $n\ge1$ (erratum S1-2); torus; $\mathbb{RP}^n$ compact Hausdorff, $\mathbb{RP}^1\cong S^1$ | edited |
| 3.9 | problem-3-9 | Core: cell complexes | ★★ | Attaching cells, finite CW complexes; compact; characteristic maps; structures on $S^n$, torus, $M_g$, $\mathbb{RP}^n$; (e) every finite CW complex is Hausdorff, proved directly by attaching cells (erratum S1-3; 11.8(b) is a second proof) | edited |
| Exit 3 | exit-3 | What sequences proved | ★★ | Which sequence proofs need a metric; cocountable topology defeats sequences | edited |
| 4.1 | problem-4-1 | Core: where sequences fail (NF 1.1) | ★ | $\{0,1\}^I$, $I$ uncountable: $\mathbf 1\in\overline A$ (finite supports), no sequence from $A$ reaches it, the net $\mathbf 1_F$ does | edited |
| 4.2 | problem-4-2 | Core: nets detect closure (NF 1.2) | ★★ | $p\in\overline A$ iff a net in $A$ converges to $p$; choice-free net on pairs $(U,a)$; split into (a)–(c) | edited |
| 4.3 | problem-4-3 | Core: nets detect continuity (NF 1.3) | ★ | Continuity iff preservation of net limits; (b) via 4.2 and 1.3(a)(iv) | edited |
| 4.4 | problem-4-4 | Transfer: a sequence test gives the wrong answer (NF 1.4) | ★★ | Countable-support set $S$ sequentially closed, not closed; sequentially open topology; two topologies, same convergent sequences | edited |
| 4.5 | problem-4-5 | Core: where sequences suffice (NF 1.5) | ★ | Countable neighborhood base (recalled): sequences detect closure and continuity; (d) recalls 3.7(a); $\mathbf 1$ has no countable base | edited |
| 4.6 | problem-4-6 | Transfer: a point at the end of a long line (NF 1.6) | ★★ | $\omega_1\in\overline{[0,\omega_1)}$, no sequence reaches it, the identity net does | edited |
| 4.7 | problem-4-7 | Transfer: unordered sums (NF 1.7) | ★★ | Summable families: sup criterion, countable support, absolute summability *(Harder.)*, $(-1)^n/n$, series as a subnet. Cited by Analysis Book I as NF 1.7 | edited |
| Exit 4 | exit-4 | What the proofs used | ★ | List the eventual-membership facts the proofs of 4.2–4.3 used (one line) | edited |
| 5.1 | problem-5-1 | Core: bases and tails (NF 2.1) | ★ | Filter bases generate filters; tails generate the tail filter | edited |
| 5.2 | problem-5-2 | Application: same filter, different nets (NF 2.2) | ★ | $1/n$ and its doubled version: same tail filter; membership tests | edited |
| 5.3 | problem-5-3 | Application: same limits, different filters (NF 2.3) | ★ | $0$ and $1/n$: same limits, different tail filters; split into (a)–(b) | edited |
| 5.4 | problem-5-4 | Core: every filter is exactly a tail filter (NF 2.4) | ★★ | Net on pairs $(B,b)$; tails are the members; filters = tail filters | edited |
| 5.5 | problem-5-5 | Extension: a set's worth of nets (NF 2.5) | ★★ | Filters form a set, nets do not. **Rating lowered from ★★★ to ★★** (author's decision, 2026-12-08): (a), (b) are immediate from 5.4 and (c) needs one idea. Still an Extension problem, still on the skip list and the short course's omission list | edited |
| Exit 5 | exit-5 | The neighborhood filter as a tail filter | ★ | $\mathcal N(p)$ via 5.4, compared with 4.2(b) for $A=X$ | edited |
| 6.1 | problem-6-1 | Core: recover the topology (NF 3.1) | ★ | $\mathcal N(p)$ smallest filter converging to $p$; nets vs tail filters; convergence determines the topology | edited |
| 6.2 | problem-6-2 | Core: pushforward and continuity (NF 3.2) | ★ | Pushforward functorial and compatible with tail filters; continuity iff preservation of filter limits | edited |
| 6.3 | problem-6-3 | Transfer: limits in analysis are filter limits (NF 3.3) | ★★ | Punctured neighborhood filter; $\varepsilon$–$\delta$, one-sided, at infinity, sequences; composition of limits; countable bases and Heine's criterion | edited |
| 6.4 | problem-6-4 | Core: closure (NF 3.4) | ★ | $p\in\overline A$ iff a filter containing $A$ converges to $p$; split into (a)–(b) | edited |
| 6.5 | problem-6-5 | Core: uniqueness and separation (NF 3.5) | ★★ | Hausdorff iff unique filter limits; indiscrete; cofinite (T1 recalled from 1.6(c)) | edited |
| 6.6 | problem-6-6 | Core: product convergence (NF 3.6) | ★★ | Filter converges in a product iff coordinatewise; nets; where finiteness is used; box topology fails; split into (a)–(d). **(e) added (I-3D, author decision 9):** the Hilbert cube $[0,1]^{\mathbb N}$: sequences converge iff coordinatewise; $e^{(k)}\to0$ but not uniformly nor in the box topology; countable neighborhood base, so sequences suffice (4.5) | edited |
| 6.7 | problem-6-7 | Three proofs and Core: initial topologies (NF 3.7) | ★★ | (a) filters **and nets** converge in an initial topology iff images do (E12 second half); universal property by filters and nets vs 2.1(b) | edited |
| Exit 6 | exit-6 | Limits are not enough | ★ | Tail filter of $0,1,0,1,\dots$: no limit, refined by filters converging to $0$ and to $1$ | edited |
| 7.1 | problem-7-1 | Core: clustering is possible refinement (NF 4.1) | ★★ | Cluster points of nets and filters; $\bigcap\overline B$; cluster point iff a refinement converges | edited |
| 7.2 | problem-7-2 | Core: from frequent visits to a convergent subnet (NF 4.2) | ★★ | Subnets refine; triples $(d,U,e)$ give a convergent subnet | edited |
| 7.3 | problem-7-3 | Core: subnets are refinements (NF 4.3) | ★★★ | Triples $(B,d,e)$: tail filters of subnets = refinements of the tail filter; three conventions; non-subsequence subnet. Bridge before it | edited |
| 7.4 | problem-7-4 | Core: four faces of compactness (NF 4.4) | ★★ | Compact ⇔ closed FIP ⇔ filters cluster ⇔ nets have convergent subnets; guided parts (a)–(c) added | edited |
| 7.5 | problem-7-5 | Three proofs: closed projections (NF 4.5) | ★★ | $\pi_X:X\times K\to X$ closed: nets, filters, tube lemma recalled (3.5(a)) | edited |
| 7.6 | problem-7-6 | Extension: closed projections force compactness (NF 4.6) | ★★★ | Kuratowski–Mrówka via the space $K\cup\{\infty\}$ built from a filter | edited |
| 7.7 | problem-7-7 | Three proofs: continuous images (NF 4.7) | ★★ | Filter proof, net proof (choice of preimages), traditional = 3.4(a) | edited |
| 7.8 | problem-7-8 | Transfer: sequentially compact but not compact (NF 4.8) | ★★★ | $[0,\omega_1)$ sequentially compact, not compact; $[0,\omega_1]$ compact two ways; the tail filter of $[0,\omega_1)$ | edited |
| 7.9 | problem-7-9 | Three proofs: classical compactness facts (NF 4.9) | ★★ | Closed subsets, compact subsets of Hausdorff, closed maps, bijections: nets and filters; traditional recalled from 3.4(a),(c) | edited |
| 7.10 | problem-7-10 | Three proofs: the unit interval (NF 4.10) | ★★ | $[0,1]$ compact: traditional = 3.5(c) recalled; infimum for filters; lim sup for nets | edited |
| Exit 7 | exit-7 | Filters on two points | ★ | All filters on $\{0,1\}$; the maximal ones and their limits | edited |
| 8.1 | problem-8-1 | Core: the dichotomy (NF 5.1) | ★ | Ultrafilter iff contains $B$ or complement; principal ultrafilters; finite set forces principal | edited |
| 8.2 | problem-8-2 | Core: pushforwards, ultranets, and limits (NF 5.2) | ★★ | Pushforward of ultrafilter; ultranet iff ultrafilter tails; cluster point is limit, two ways | edited |
| 8.3 | problem-8-3 | Core: the ultrafilter lemma (NF 5.3) | ★★ | Zorn, empty chain; nonprincipal ultrafilters on infinite sets | edited |
| 8.4 | problem-8-4 | Core: ultrafilters see everything (NF 5.4) | ★★ | Filter = intersection of its ultrafilters; convergence and clustering via ultrafilters; ultrafilter convergence determines topology | edited |
| 8.5 | problem-8-5 | Core: compactness via ultrafilters (NF 5.5) | ★ | Compact iff every ultrafilter converges; split into (a)–(b) | edited |
| 8.6 | problem-8-6 | Core: every net has a universal subnet (NF 5.6) | ★★★ | Via 8.3, 7.3, 8.2; compactness by universal nets; nets alone stall. Bridge before it | edited |
| 8.7 | problem-8-7 | Transfer: ultrafilters as two-valued measures (NF 5.7) | ★★ | Bijection with two-valued finitely additive measures; nonprincipal not countably additive | edited |
| 8.8 | problem-8-8 | Transfer: ultralimits (NF 5.8) | ★★★ | $\lim_{\mathcal U}$ exists, unique, linear, multiplicative; $(-1)^n$; shift; subsequential limits *(Harder.)*. Lead carries a choice tag for the existence of $\mathcal U$ (erratum S3-1), kept by the author's decision (§0) | edited |
| Exit 8 | exit-8 | A product of two compact spaces, by ultrafilters | ★ | $X\times K$ compact via 8.5 and 6.6 | edited |
| 9.1 | problem-9-1 | Four proofs (I): the tube lemma (NF 6.1) | ★ | (a)–(b) recall 3.5(b); (c) why it does not extend to infinite products | edited |
| 9.2 | problem-9-2 | Four proofs (II): Alexander's subbase lemma (NF 6.2) | ★★★ | Alexander's lemma by Zorn; Tychonoff from cylinders; uses of choice | edited |
| 9.3 | problem-9-3 | Core and Four proofs (III): ultrafilters (NF 6.3) | ★★ | **Tychonoff's theorem (E11)**; one ultrafilter, coordinate limits, 6.6 and 8.5; empty products; Hausdorff case; split into (a)–(c) | edited |
| 9.4 | problem-9-4 | Four proofs (IV): universal nets (NF 6.4) | ★★ | Tychonoff via 8.6 and 7.4(iv); comparison of 9.1–9.4 | edited |
| 9.5 | problem-9-5 | Extension: Tychonoff implies choice (NF 6.5) | ★★★ | Kelley: $Y_i=X_i\cup\{\star_i\}$, FIP of $\pi_i^{-1}(X_i)$ | edited |
| 9.6 | problem-9-6 | Core: topology and the original points (NF 6.6) | ★ | Hats: clopen basis, $\beta D$ Hausdorff, $D$ densely embedded | edited |
| 9.7 | problem-9-7 | Core: an ultrafilter of ultrafilters (NF 6.7) | ★★ | $\mathcal W\to\mathcal U$; $\beta D$ compact without Tychonoff; split into (a)–(b) | edited |
| 9.8 | problem-9-8 | Two proofs: $\beta D$ inside a cube (NF 6.8) | ★★★ | Embedding in $\{0,1\}^{\mathcal P(D)}$, closed image, compactness via Tychonoff vs 9.7 | edited |
| 9.9 | problem-9-9 | Core: the extension property (NF 6.9) | ★★ | $\bar f(\mathcal U)=\lim f_*\mathcal U$; continuity via 3.4(b); uniqueness by density and by nets; Stone–Čech of $D$ | edited |
| 9.10 | problem-9-10 | Transfer: compact but not sequentially compact (NF 6.10) | ★★ | $(e_n)$ in $\beta\mathbb N$: no convergent subsequence, a convergent subnet | edited |
| 9.11 | problem-9-11 | Transfer: ultralimits as extensions (NF 6.11) | ★★★ | $\bar x(\mathcal U)=\lim_{\mathcal U}x_n$; bounded sequences ≅ $C(\beta\mathbb N)$ as rings *(Harder.)* | edited |
| Exit 9 | exit-9 | Three roles of filters | ★ | Locate the three roles in Chapters 5–9 and the fourth in Chapter 10 | edited |
| 10.1 | problem-10-1 | Core: Cauchy filters (NF 7.1) | ★ | Cauchy nets vs tail filters; convergent ⇒ Cauchy; Cauchy + cluster point ⇒ convergent | edited |
| 10.2 | problem-10-2 | Core: completeness (NF 7.2) | ★★ | Completeness by sequences, filters, nets; guided parts (a)–(c) added | edited |
| 10.3 | problem-10-3 | Transfer: Riemann sums as a net (NF 7.3) | ★★ | Refinement preorder directed, not partial; Cauchy net of Riemann sums; mesh preorder, same limit | edited |
| 10.4 | problem-10-4 | Core: from convergence to topology (NF 7.4) | ★★ | Convergence spaces; open sets of a convergence; topological iff coincides with $\tau$ | edited |
| 10.5 | problem-10-5 | Extension: almost-everywhere convergence is not topological (NF 7.5) | ★★★ | Subsequence principle; typewriter sequence; no a.e. topology. Null sets defined in a Background paragraph. (c) reworded by I-3 to fix the limits (errata log). The Background now also asks for the proof that $[0,1]$ is not null, and (c) points to it (erratum S4-1). Cited by Analysis Book I as NF 7.5 | edited |
| 10.6 | problem-10-6 | The dictionary (NF E.1) | ★ | Complete the dictionary; which rows are more than translations | edited |
| 10.7 | problem-10-7 | The proof ledger (NF E.2) | ★★ | Ledger of what each multiple proof used | edited |
| 10.8 | problem-10-8 | Nets are not redundant (NF E.3) | ★★ | Essay: when nets, when covers, why filters | edited |
| Exit 10 | exit-10 | Cauchy filters without diameters | ★ | Cauchy filters via $\varepsilon$-small sets $B\times B\subseteq\{\rho<\varepsilon\}$, the form used in Chapter 16 | edited |
| 11.1 | problem-11-1 | Core: how separation axioms behave | ★★ | (a) Closed-neighborhood forms of "separates points from closed sets" and "separates closed sets"; normal ⇒ regular ⇒ Hausdorff; (b) subspaces and products of T1, Hausdorff, regular spaces (Sorgenfrey plane regular); (c) closed subspaces of normal spaces are normal; (d) $\mathbb R_K$ is Hausdorff, not regular | drafted (I-4) |
| 11.2 | problem-11-2 | Core: which spaces are normal | ★★ | **E1:** (a) metric spaces are normal, via $d(x,A)/(d(x,A)+d(x,B))$; (b) compact Hausdorff spaces are normal (3.4(a), choice-free); (c) regular Lindelöf ⇒ normal (shrinking $U_n'$, $V_n'$), so second countable regular ⇒ normal; (d) $\mathbb R_\ell$ normal, two proofs (via (c); directly, choice-free) | drafted (I-4) |
| 11.3 | problem-11-3 | Extension: normality is not preserved by products or subspaces (retitled by I-4; outline: "products need not be normal") | ★★★ | (a) Jones's lemma as an injection $\mathcal P(E)\to\mathcal P(Q)$ (choice flagged); (b) Cantor's theorem, $\mathcal P(\mathbb Q)\hookrightarrow\mathbb R$: no closed discrete set $\cong\mathbb R$; (c) Sorgenfrey plane not normal, not Lindelöf; (d) deleted Tychonoff plank $T^*\subseteq[0,\omega_1]\times Z$: open subspace of a normal space, not normal | drafted (I-4) |
| 11.4 | problem-11-4 | Core: Urysohn's lemma | ★★★ | **E2**, for every space that separates closed sets: (a) dyadic family $U_r$; (b) $f=\inf\{r:x\in U_r\}$; (c) continuity via the subbasis of rays; (d) dependent choice; (e) Urysohn functions characterize normality; (f) zero sets are closed $G_\delta$; $\{\omega_1\}$ is not a zero set of $[0,\omega_1]$. Bridge (dyadic rationals level by level, example on $[0,3]$) before it | drafted (I-4) |
| 11.5 | problem-11-5 | Two proofs: Urysohn's lemma for metric spaces | ★★ | (a) Traditional, via 11.2(a) and 11.4 (DC); (b) explicit $g$: exact zero sets, Lipschitz constant $1/d(A,B)$ and its sharpness, choice-free family $U_r=\{g<\tfrac{1+r}2\}$; (c) compare: choice, Lipschitz bounds, generality | drafted (I-4) |
| Prerequisite | prep-uniform-limits | Uniform limits and the M-test | ★ | Uniform limits of continuous real functions on a space are continuous; Weierstrass M-test; $x^n$ on $[0,1]$. Placed before 11.6 | drafted (I-4) |
| 11.6 | problem-11-6 | Core: the Tietze extension theorem | ★★★ | **E4**, for every space that separates closed sets: (a) one-third step; (b) bounded case, same bound, values in $[a,b]$; (c) unbounded case via $\theta(t)=t/(1+|t|)$ and an Urysohn correction, values in $(a,b)$; (d) Tietze characterizes normality; (e) hypotheses: closed $A$, cube-valued maps extend, $S^1$-valued need not (Volume II, E20); choice (DC; none for metric $X$). Bridge (approximating in thirds) before it | drafted (I-4) |
| 11.7 | problem-11-7 | Core: completely regular spaces and the cube | ★★ | (a) normal ⇒ c.r. ⇒ regular; subspaces and products; LCH ⇒ c.r. forward to 13.3; (b) **embedding** $X\to[0,1]^{C(X,[0,1])}$ via initial topologies (2.1), and for any family $\mathcal F$ separating points from closed sets (used by 12.2); choice-free; (c) c.r. ⇔ subspace of a compact Hausdorff space; compact Hausdorff ⇔ closed subspace of a cube (CT 12E prerequisite (d)) | drafted (I-4) |
| 11.8 | problem-11-8 | Application: quotients by closed relations | ★★ | (a) For compact Hausdorff $X$: $X/R$ Hausdorff ⇔ $R$ closed (closed projection, normality, saturated shrinking); tests 3.8(a), 3.9(e); (b) **a second proof**, through normality, that finite CW complexes are Hausdorff ($R=\Delta\cup\Gamma\cup\Gamma^t\cup(\varphi\times\varphi)^{-1}\Delta$, induction on skeleta), and that $\mathbb{RP}^n$ is Hausdorff (antipodal graph); (c) comparison with the direct proof of 3.9(e) (author's decision, 2026-12-08; outline §5) | drafted (I-4) |
| Exit 11 | exit-11 | What closed maps preserve | ★★ | T1 and normality pass to closed continuous images; Hausdorff, regular, c.r. do not (deleted plank with $A$, $B$ collapsed); summary for closed images, subspaces, products | drafted (I-4) |
| 12.1 | problem-12-1 | Core: countable products of metric spaces | ★★ | (a) $D=\sup_n\min(d_n,1)/n$ induces the product topology (two basis comparisons; roles of truncation and weights; $\sum2^{-n}\min(d_n,1)$ also works); (b) $Q$ metrizable; countable products and subspaces of metrizable spaces; $\mathbb R^{\mathbb N}$, $\mathbb N^{\mathbb N}$; (c) uncountable products of T1 spaces with ≥2 points are not first countable, two proofs (direct; via 4.5(e)); the cube of 11.7(b) is not metrizable in general. Worked example (three metrics on $Q$) before it | drafted (I-5) |
| 12.2 | problem-12-2 | Core: Urysohn's metrization theorem | ★★★ | **E6**: second countable regular ⇒ metrizable. (a) normal by 11.2(c); (b) Urysohn functions $g_{n,m}$ for admissible pairs $\overline{B_n}\subseteq B_m$ separate points from closed sets; (c) embedding in $Q$ by 11.7(b), metric $\rho$; where T1 is used; (d) second countable regular ⇔ subspace of $Q$ ⇔ separable metrizable; (e) hypotheses: $\mathbb R_K$, $\mathbb R_\ell$ (delivers 3.7(c)'s promise), Sorgenfrey plane. Bridge (separating families; $[0,1)\to[0,1]^2$; tents on $\mathbb R$) before it | drafted (I-5) |
| 12.3 | problem-12-3 | Core: compact metrizable spaces | ★★ | **E6 corollary**: (a) compact Hausdorff is metrizable ⇔ second countable; compact metric spaces are closed subspaces of $Q$; Sierpiński space; (b) Hausdorff continuous images of compact metric spaces are metrizable (sets $W_F=Y\setminus f(K\setminus F)$, as in Exit 11(a)); $S^1$, torus, $\mathbb{RP}^n$, finite CW complexes; (c) Cantor set, $\{0,1\}^{\mathbb N}\to[0,1]$; $\{0,1\}^{\mathbb R}$ and $[0,\omega_1]$ compact Hausdorff, not metrizable | drafted (I-5) |
| 12.4 | problem-12-4 | Two proofs: the Hilbert cube is compact | ★★ | (a) Tychonoff (9.3); (b) choice-free bisection Bolzano–Weierstrass, diagonal subsequence, 6.6(e), then 3.6(e) (countable choice); (c) compare: $\{0,1\}^{[0,1)}$ compact, not sequentially compact (binary digits); choice; metric; link to 14.6 | drafted (I-5) |
| 12.5 | problem-12-5 | Core: paracompactness and partitions of unity | ★★★ | (a) locally finite families: closures, $\overline{\bigcup A_\alpha}=\bigcup\overline{A_\alpha}$, compact sets, locally finite sums; closed subspaces of paracompact spaces; (b) paracompact Hausdorff ⇒ regular ⇒ normal (choice-free); Sorgenfrey plane, deleted plank not paracompact; (c) shrinking lemma (indexed, locally finite); finite covers of normal spaces (for 13.4); (d) partitions of unity subordinate to any indexed open cover, and the converse; CT 12I, 13.4 compared; (e) compact spaces, and Hausdorff spaces with an exhaustion $K_m\subseteq\operatorname{int}K_{m+1}$ (so $\mathbb R^n$), are paracompact. Bridge (tents on $\mathbb R$; a non-locally-finite sum) before it | drafted (I-5) |
| 12.6 | problem-12-6 | Extension: every metric space is paracompact (Stone) | ★★★ | M. E. Rudin's proof: well-ordered cover, $V_{\alpha,n}$ from balls $B(x,2^{-n})$ with conditions 1–3; (a) $\overline{V_{\alpha,n}}\subseteq U_\alpha$; (b) cover; (c) each stage $2^{-n}$-discrete; (d) locally finite; (e) explicit partition of unity from $\min(1,d(x,X\setminus V_{\alpha,n}))$, compared with 12.5(d); (f) third proof that metric spaces are normal; no choice for covers indexed by $\mathbb N$; compact non-metrizable spaces are paracompact. Bridge (the construction for $(-\infty,1)$, $(0,\infty)$ on $\mathbb R$) before it | drafted (I-5) |
| Exit 12 | exit-12 | Metrization beyond Urysohn, and manifolds | ★★ | (a) Nagata–Smirnov (cited); 12.2 as a special case; the "only if" half proved from 12.6; (b) Smirnov (cited); tests: uncountable disjoint union of lines, line with two origins; (c) topological manifolds are regular, hence metrizable (12.2), paracompact, with partitions of unity; why 12.2 suffices; (d) summary of routes and obstructions | drafted (I-5) |
| 13.1 | problem-13-1 | Core: local compactness | ★★ | **E7 part, E3 lemma.** (a) Hausdorff: locally compact ⇔ base of compact neighborhoods (via 3.4(b) inside $N$); open sets with compact closure form a basis; (b) **open and closed subsets of LCH spaces are LCH** (closed case without Hausdorff); open ∩ closed; converse: an LCH subspace of a Hausdorff space is open in its closure, so $\mathbb Q$ is not LC; (c) **lemma $K\subseteq V\subseteq\overline V\subseteq U$, $\overline V$ compact**, choice-free (all admissible $W$), explicit in $\mathbb R^d$; (d) examples: discrete, compact Hausdorff, manifolds, finite products; $\mathbb R^{\mathbb N}$ and $\ell^\infty$ not LC | drafted (I-6) |
| 13.2 | problem-13-2 | Core: the one-point compactification | ★★ | **E7.** $X^*=X\cup\{\infty\}$ (complements of compact closed sets). (a) topology; $X^*$ compact for every $X$; **Hausdorff ⇔ $X$ LCH**; LCH = open subspaces of compact Hausdorff spaces; (b) uniqueness ($Y$ compact Hausdorff minus a point); (c) $\mathbb R^n\cup\{\infty\}\cong S^n$ by stereographic projection and via 3.8(b), and a new proof of 3.8(b); Riemann sphere; (d) sequences to $\infty$; $\mathbb N^*\cong\{0\}\cup\{1/n\}$; $[0,\omega_1)^*\cong[0,\omega_1]$; compare $\beta\mathbb N$; (e) $\mathbb Q$ not LC; $\mathbb Q^*$ compact, not Hausdorff, no base of compact neighborhoods (Hausdorff needed in 13.1(a)); (f) proper ⇔ $f^*$ continuous ($Y$ Hausdorff); functor; proper maps to LCH spaces closed; polynomials proper, $e^z$ not | drafted (I-6) |
| 13.3 | problem-13-3 | Core: Urysohn's lemma, LCH form | ★★ | **E3.** $K\subseteq U$ ⇒ $f\in C_c(X)$, $0\le f\le1$, $f=1$ on $K$, $\operatorname{supp}f\subseteq U$ compact. (a) 11.4 on $\overline V$ (13.1(c)) and pasting; (b) through $X^*$, reproving 13.1(c); (c) compare; explicit choice-free formula $\max(0,1-\operatorname{dist}(x,K)/r)$ in metric LCH spaces; (d) LCH ⇒ completely regular, two ways (delivers 11.7(a)); (e) deleted plank $T^*$ is LCH, not normal | drafted (I-6) |
| 13.4 | problem-13-4 | Core: partitions of unity on a compact set | ★★ | **E5**, stronger ($0\le\sum h_i\le1$ on $X$). (a) compact $H_i\subseteq U_i$ covering $K$ via finite shrinking of 12.5(c) on $\overline V$ (delivers 12.5(c)'s promise), and a second route; (b) Urysohn $g_i$ by 13.3; (c) product formula $h_i=(1-g_1)\cdots(1-g_{i-1})g_i$, $\sum h_i=1-\prod(1-g_i)$; (d) normalization $g_i/\max(1,g)$, compared with 12.5(d); (e) splitting $f=\sum fh_i$ (Riesz–Markov); comparison with 12.5(d). Bridge (two functions on $[0,3]$) before it | drafted (I-6) |
| 13.5 | problem-13-5 | Core: exhaustion by compact sets | ★★ | **E8.** (a) σ-compact LCH ⇒ exhaustion, hemicompact (DC); converse; σ-compact LCH spaces are paracompact, normal (delivers 12.5(e)); (b) **explicit $K_n=\{x\in\Omega:\lvert x\rvert \le n,\operatorname{dist}(x,\mathbb R^d\setminus\Omega)\ge1/n\}$**: compact, $K_n\subseteq\operatorname{int}K_{n+1}$, union $\Omega$, every compact set in some $K_n$ (two proofs), choice-free, $\operatorname{dist}(K_n,\partial)\ge1/n$ (Analysis Book I, Problem 2.5); (c) **same for open $\Omega\subseteq\mathbb C$** via the isometry $\mathbb C\cong\mathbb R^2$ (Analysis Book II); slit plane; (d) $\mathbb Q$ σ-compact not hemicompact; $[0,\omega_1)$ LCH not σ-compact; uncountable discrete spaces. Worked example (four open sets) before it | drafted (I-6) |
| 13.6 | problem-13-6 | Core: the Baire category theorem for LCH spaces | ★★ | (a) every LCH space is Baire (nested compact closures, DC; none if second countable); comparison with the complete-metric version (Analysis Book I); (b) closed-set form; (c) $\mathbb Q$ not $G_\delta$; continuity sets are $G_\delta$; no function continuous exactly on $\mathbb Q$ (Thomae); (d) **a nonempty countable LCH space has an isolated point** (outline corrected: "nonempty"); $\mathbb Q$ not LC (third proof); $\mathbb R$, Cantor set uncountable; (e) Sorgenfrey antidiagonal: rational and irrational points cannot be separated (delivers 11.3(c)). Bridge (nested intervals on $\mathbb R$) before it | drafted (I-6) |
| Exit 13 | exit-13 | What local compactness replaces | ★★ | (a) contrast 13.3 with 11.4: the LCH form separates a compact set from a closed set; normality used only on $\overline V$ or $X^*$; $T^*$; Hausdorff analogue; (b) Tietze, LCH form ($F\in C_c(X)$, same bound); (c) σ-compact LCH ⇒ normal, so $T^*$ is not σ-compact; (d) where Chapters 14–15 and the analysis series use 13.1–13.5 | drafted (I-6) |
| 14.1 | problem-14-1 | Core: compact-open equals compact convergence | ★★ | | planned |
| 14.2 | problem-14-2 | Core: compact convergence is metrizable on hemicompact spaces | ★★ | | planned |
| 14.3 | problem-14-3 | Core: evaluation and the exponential law | ★★★ | | planned |
| 14.4 | problem-14-4 | Core: two lemmas on equicontinuity | ★★ | | planned |
| 14.5 | problem-14-5 | Core: Ascoli's theorem, general form | ★★★ | | planned |
| 14.6 | problem-14-6 | Two proofs: the metric Ascoli theorem recovered | ★★ | | planned |
| 15.1 | problem-15-1 | Core: compactifications | ★★ | | planned |
| 15.2 | problem-15-2 | Core: Stone–Čech for Tychonoff spaces | ★★★ | | planned |
| 15.3 | problem-15-3 | Two proofs: the Stone–Čech compactification of a discrete space | ★★ | | planned |
| 15.4 | problem-15-4 | Core: $C(\beta X)$ and bounded functions | ★★ | | planned |
| 15.5 | problem-15-5 | Transfer: $\beta\mathbb N$ is large | ★★ | | planned |
| 16.1 | problem-16-1 | Core: entourages | ★★ | | planned |
| 16.2 | problem-16-2 | Core: uniform continuity on compact sets | ★★ | | planned |
| 16.3 | problem-16-3 | Core: Cauchy filters and completeness | ★★ | | planned |
| 16.4 | problem-16-4 | Core: uniform convergence and uniform equicontinuity | ★★ | | planned |
| 16.5 | problem-16-5 | Extension: completion | ★★★ | | planned |
| 16.6 | problem-16-6 | Transfer: what the topology cannot see | ★★ | | planned |

## 3. Exports (to the analysis series)

| Export | Provisional location (outline) | Confirmed problem number | Confirmed by | Consumed by |
|---|---|---|---|---|
| E1 Normality (metric; compact Hausdorff) | 11.2(a), (b) | **11.2(a)** (metric spaces are normal) and **11.2(b)** (compact Hausdorff spaces are normal; choice-free). Also 11.2(c): regular Lindelöf spaces are normal | I-4 (drafted); to be confirmed by I-10 | III.16; used by E2–E4 |
| E2 Urysohn's lemma | 11.4 | **11.4**, proved for every space that *separates closed sets* (stronger than E2: T1 not used); dependent choice (11.4(d)). Converse 11.4(e) | I-4 (drafted); to be confirmed by I-10 | used by E3, E4 |
| E3 Urysohn, LCH form, with the $K\subseteq V\subseteq\overline V\subseteq U$ lemma | 13.1(c), 13.3 | **13.1(c)** (bold: the lemma, choice-free; second proof in 13.3(b)) and **13.3** (bold lead: $f\in C_c(X)$, $0\le f\le1$, $f=1$ on $K$, $\operatorname{supp}f$ compact $\subseteq U$), proved twice, **13.3(a)** (11.4 on $\overline V$) and **13.3(b)** (through $X^*$). Choice-free formula for metric LCH spaces in 13.3(c). Hypotheses: LCH; 11.2(b) and 11.4 applied to a compact Hausdorff space. Choice: dependent (11.4) | I-6 (drafted); to be confirmed by I-10 | I.5, III.16 |
| E4 Tietze, bounded and unbounded | 11.6 | **11.6(b)** (bounded: $f:A\to[-M,M]$ extends with the same bound; also $[a,b]$-valued) and **11.6(c)** (unbounded: $f:A\to\mathbb R$ extends; also $(a,b)$-valued), for closed $A$ in any space that separates closed sets (stronger than E4). Converse 11.6(d). Choice: dependent, through 11.4; none for metric $X$ (11.6(e)) | I-4 (drafted); to be confirmed by I-10 | I.2, I.5 |
| E5 Partitions of unity on compact sets, LCH | 13.4 | **13.4** (bold lead), stronger than E5: also $0\le\sum_ih_i\le1$ on all of $X$, and $\operatorname{supp}h_i$ compact. Construction 13.4(a)–(c) (compact pieces via 13.1(c) and the finite shrinking of 12.5(c); Urysohn functions 13.3; product formula); alternative 13.4(d) (normalization by $\max(1,g)$); the splitting $f=\sum fh_i$ in 13.4(e). Choice: dependent (finitely many uses of 11.4) | I-6 (drafted); to be confirmed by I-10 | III.16 |
| E6 Urysohn metrization; compact Hausdorff metrizable iff second countable | 12.2, 12.3(a) | **12.2** (bold: a second countable regular space is metrizable; proved as an embedding in the Hilbert cube, 12.2(c), with the explicit metric $\rho$; stronger form **12.2(d)**: second countable regular ⇔ subspace of $Q$ ⇔ separable metrizable) and **12.3(a)** (bold: a compact Hausdorff space is metrizable iff it is second countable). Also 12.3(b): Hausdorff continuous images of compact metric spaces are metrizable. Hypotheses used: regular includes T1 (used for injectivity, 12.2(c)); normality comes from 11.2(c). Choice: countable (one Urysohn function per admissible pair) and dependent (11.4); "only if" of 12.3(a) countable, through 3.7(b) | I-5 (drafted); to be confirmed by I-10 | III.16 |
| E7 One-point compactification; open subsets of LCH spaces | 13.2(a), 13.1(b) | **13.2(a)** (bold: $X^*$ is Hausdorff iff $X$ is LCH; in particular the one-point compactification of an LCH space is compact Hausdorff; $X^*$ is compact for every $X$; also: LCH = open subspaces of compact Hausdorff spaces), uniqueness **13.2(b)**; **13.1(b)** (bold: open and closed subsets of LCH spaces are LCH). No choice | I-6 (drafted); to be confirmed by I-10 | III.16 |
| E8 Exhaustion by compacts, explicit for open $\Omega\subseteq\mathbb R^d$ and for open $\Omega\subseteq\mathbb C$ | 13.5(b), (c) | **13.5(a)** (bold: σ-compact LCH ⇒ compact $K_1\subseteq\operatorname{int}K_2\subseteq K_2\subseteq\cdots$, union $X$, every compact set in some $K_n$; DC), **13.5(b)** (bold: $\mathbb R^d$, $K_n=\{x\in\Omega:\lvert x\rvert \le n,\ \operatorname{dist}(x,\mathbb R^d\setminus\Omega)\ge1/n\}$, $\operatorname{dist}(x,\varnothing)=+\infty$: compact, $K_n\subseteq\operatorname{int}K_{n+1}$, $\bigcup K_n=\Omega$, every compact subset in some $K_n$; also $\operatorname{dist}(K_n,\mathbb R^d\setminus\Omega)\ge1/n$; choice-free) and **13.5(c)** (bold: the same for open $\Omega\subseteq\mathbb C$, via the isometry $\mathbb C\cong\mathbb R^2$). Analysis Book I's Problem 2.5 cites 13.5(b); Book II cites 13.5(c) | I-6 (drafted); to be confirmed by I-10 | I.2 (Problem 2.5), I.5, II.9 |
| E9 Compact convergence metrizable; equals compact-open | 14.1, 14.2 | | | II.9 |
| E10 General Ascoli (Munkres 47.1), with Lemmas A and B | 14.4, 14.5 | | | I.2, II.9 |
| E11 Tychonoff | 9.3 (9.1–9.4) **9.3** (statement in bold: every product of compact spaces is compact; empty products in 9.3(b)); other proofs 9.1 (finite products, recalling 3.5(b)), 9.2 (Alexander), 9.4 (universal nets) | I-2; **confirmed I-3**, published in `Topology-I-Exports-v1.md` | I.2, III.16 |
| E12 Initial topologies: universal property; nets and filters | 2.1, 6.7 | First half: **2.1(b)** (universal property, with its characterization of the initial topology), **2.1(d)** (subspace and product as special cases), 2.1(a) (construction and subbasis). Second half: **6.7(a)**, for filters **and nets** | I-1, I-2; **confirmed I-3**, published in `Topology-I-Exports-v1.md` | III.16 |
| E13 Polygonal path-connectedness; components in locally path-connected spaces | 3.3, 3.2(c) | **3.3(a)** (proved for open connected subsets of any normed space, stronger than required); **3.2(c)** | I-1; **confirmed I-3**, published in `Topology-I-Exports-v1.md` | II.7 |
| E14 Stone–Čech for Tychonoff spaces; $C(\beta\mathbb N)\cong\ell^\infty$ | 15.2, 15.4 | | | III.14 |
| E15 Uniform spaces (definitions, uniform continuity, uniform equicontinuity, Cauchy filters, completion, the entourage lemma) | 16.1–16.5 (lemma: 16.2) | | | optional |

## 4. *Nets and Filters* numbering map

NF Part $p$ (for $p=1,\dots,7$) becomes Chapter $p+3$, same order. NF 0.1 → 2.2, 0.2 → 3.4, 0.3 → T2, 0.4 → T1, 0.5 → T3, 0.6 → 1.5; NF E.1–E.3 → 10.6–10.8. Record here any deviation made during conversion. I-1: NF 0.1 → 2.2, 0.2 → 3.4, 0.3 → T2, 0.4 → T1, 0.5 → T3 (+ new part (d)), 0.6 → 1.5 (generalized; + parts (c), (d)) as planned; content kept, wording adapted to house format. The complete map is published in `Topology-I-Exports-v1.md` by session I-3 (the analysis series cites *Nets and Filters* 1.7 and 7.5, which become 4.7 and 10.5).

I-2: Parts 1–7 and the Epilogue mapped exactly as planned (NF 1.1–1.7 → 4.1–4.7, 2.1–2.5 → 5.1–5.5, 3.1–3.7 → 6.1–6.7, 4.1–4.10 → 7.1–7.10, 5.1–5.8 → 8.1–8.8, 6.1–6.11 → 9.1–9.11, 7.1–7.5 → 10.1–10.5, E.1–E.3 → 10.6–10.8). No problem moved. Deviations at the level of parts and sub-references, for the published map:

| NF reference | Here | Note |
|---|---|---|
| 0.1(c) | 2.2(c) for products; 2.1(b) for initial topologies | NF 3.7(d) and the three-proofs table now cite 2.1(b), the traditional proof of the general case |
| 0.2(a), (b), (c) | 3.4(a) | Part I merged them into one part |
| 0.2(d) | **3.4(b)** | The outline's example "0.2(d) → 3.4(d)" is wrong: 3.4(d) is the extreme value theorem |
| 0.5, 0.6 | T3, 1.5 | as planned |
| 1.2, 1.3, 2.3, 3.4, 3.6, 4.4, 5.5, 6.3, 6.7, 7.2, E.1, E.3 (no lettered parts in NF) | 4.2(a)–(c), 4.3(a)–(b), 5.3(a)–(b), 6.4(a)–(b), 6.6(a)–(d), 7.4(a)–(c), 8.5(a)–(b), 9.3(a)–(c), 9.7(a)–(b), 10.2(a)–(c), 10.6(a)–(b), 10.8(a)–(c) | NF statement kept as the lead (or split at sentence boundaries); guided parts added where needed. 7.4 keeps the roman (i)–(iv), so "4.4(iii)" → "7.4(iii)" is stable |
| 3.7(a) | 6.7(a), now also stating the net version | export E12 requires nets and filters |
| E.2 items 1–5 | 10.7(a) items 1–5; questions in 10.7(b) | |
| 3.6 | 6.6(a)–(d), and **new 6.6(e)** (the Hilbert cube) | Added by I-3D (author decision 9), at the end of the problem; no renumbering. The exports file's map row for NF 3.6 ("Split into (a)–(d)") must be updated when the file is next extended (I-10): "Split into (a)–(d); (e) added: the Hilbert cube". |

I-3 (editor): every problem-level entry above was checked against the merged part file; no problem moved and no further deviation was introduced. The complete old → new map, problem by problem from NF 0.1 to E.3 with the deviations above, is published in `Topology-I-Exports-v1.md` (section 1). **These numbers are now stable**; any later move needs a concordance row in section 10 and in the exports file. The analysis series' citations NF 1.7 and NF 7.5 are 4.7 and 10.5.


## 5. Definitions register

I-3D: every term in this register is set in **bold** at its point of definition (author decision 3), in Part I as in Part II. Recalled terms and alternative names ("subbase", "proper filter") stay in italics.

| Term | Defined in | Notes |
|---|---|---|
| partial order, chain, upper bound, strict upper bound, supremum, maximal element, well-order, countable | Toolkit (Definitions) |  |
| countable choice, dependent choice | Toolkit (Starting point) | flag tags *(Choice: ...)* |
| immediate successor | T3(a) |  |
| $[0,\omega_1)$, $[0,\omega_1]$ | T3(b),(d) |  |
| topology, open, closed, coarser/finer, discrete, indiscrete, cofinite topology, basis, subbasis, neighborhood, neighborhood base, closure, interior, boundary, dense, subspace topology, isolated point, continuous, continuous at $x$, homeomorphism, convergent sequence, T1, Hausdorff, open/closed ball, metric topology, metrizable, normed space | Ch. 1 Definitions | subspace topology defined here, identified as initial in 2.1(d); product $X\times X$ basis stated in 1.6(d) ahead of 2.2 |
| Sorgenfrey line $\mathbb R_\ell$ | 1.1(c) | used in 1.2(d), 3.7(c), 11.2, 11.3, 12.2 |
| equivalent metrics | 1.4(d) |  |
| order topology, open rays | 1.5 | general total orders (no least element needed) |
| initial topology, final topology, product topology, cylinder, box topology, quotient map, saturated, quotient space $X/{\sim}$, $X/A$, disjoint union, open map, closed map, embedding | Ch. 2 Definitions |  |
| closed embedding, open embedding | Ch. 2 Definitions | added by I-3 (used in 2.5(a), 3.9 without a definition) |
| adjunction space $X\cup_fY$ | 2.5 |  |
| connected (**$\varnothing$ is connected**, Munkres; stated in the Definitions with where it matters, I-3D), separation, interval, path, path-connected, component, path component, locally path-connected, open cover, subcover, compact, sequentially compact, diameter, bounded, totally bounded, $d(x,A)$, Lebesgue number, first countable, second countable, separable, Lindelöf, $S^n$, $D^n$ | Ch. 3 Definitions | first countable overlaps NF 1.5's 'countable neighborhood base' (now 4.5): reconciled (I-3), 4.5 recalls the term and does not redefine it |
| segment, polygonal path, polygonally path-connected | 3.3 |  |
| $\mathbb{RP}^n$ | 3.8(d) |  |
| attaching a cell, finite CW complex, skeleton $X^k$, characteristic map, open cell, $M_g$ | 3.9 |  |
| cocountable topology | Exit 3(c) |  |
| preorder, directed set, net, eventually in, net convergence | Ch. 4 Definitions | sequences are nets indexed by $\mathbb N$ |
| support (of a point of $\{0,1\}^I$) | 4.1 |  |
| sequentially open | 4.4(b) |  |
| countable neighborhood base, continuous at $p$ | recalled in 4.5 (Ch. 1, 3.7) | not redefined (resolves I-1 open question) |
| summable family, sum | 4.7 |  |
| filter (proper), filter base, generated filter, tail $T_d$, tail filter, principal filter, cofinite (Fréchet) filter | Ch. 5 Definitions, 5.1(a) | "filter" always proper |
| refines, finer, strict refinement | Why nets and filters (Conventions) |  |
| neighborhood filter $\mathcal N(p)$, filter convergence, pushforward | Ch. 6 Definitions |  |
| punctured neighborhood filter, $\lim_{x\to a}$ as a filter limit | 6.3 |  |
| frequently in, cluster point (net, filter), subnet (Kelley; Willard; Aarnes–Andenæs) | Ch. 7 Definitions |  |
| finite intersection property (FIP) | 7.4 |  |
| lim sup of a net | 7.10(c) |  |
| ultrafilter, ultranet / universal net, principal ultrafilter | Ch. 8 Definitions |  |
| two-valued measure | 8.7 |  |
| $\mathcal U$-limit | 8.8 |  |
| subbasis also called subbase | recalled in 9.2 (1.1(b)) | name "Alexander's subbase lemma" kept |
| dense embedding | 9B Definitions | added by I-3 (used in 9.6(c)) |
| clopen, $\beta D$, hat sets, Stone–Čech compactification | 9B Definitions | Chapter 15 generalizes; basis, dense, embedding recalled not redefined |
| Cauchy filter, Cauchy net (metric) | Ch. 10 Definitions | diameter recalled from Ch. 3; Chapter 16 generalizes |
| tagged partition, Riemann sum, mesh | 10.3 |  |
| convergence (on a set), topological convergence | 10A, before 10.4 |  |
| null set, almost everywhere | Background before 10.5 | elementary definition; Analysis Book I owns Lebesgue measure |
| $\varepsilon$-small set | Exit 10 | preview of entourages (Ch. 16) |
| separates points from closed sets, separates closed sets, regular, normal, Urysohn function, completely regular, Tychonoff space, $C(X)$, $C(X,[0,1])$, cube $[0,1]^J$ | Ch. 11 Definitions | T1 is part of regular, normal and completely regular (outline; Munkres), with a note on other conventions (T3, T3½, T4). 11.4 and 11.6 are stated for spaces that separate closed sets. T1 and Hausdorff recalled from Ch. 1, not redefined |
| $\mathbb R_K$ (the K-topology) | 11.1(d) | Hausdorff, not regular |
| Sorgenfrey plane $\mathbb R_\ell\times\mathbb R_\ell$ | 11.1(b), 11.3(c) | name only (a product) |
| discrete subset | 11.3 (lead) | subspace topology discrete |
| deleted Tychonoff plank $T^*$ | 11.3(d) | $T=[0,\omega_1]\times Z$, $Z=\{0\}\cup\{1/n\}$ |
| dyadic rationals $\mathcal D$, levels $\mathcal D_n$, neighbors $r^\pm$ | Bridge before 11.4 | |
| zero set, $G_\delta$ set | 11.4(f) | $G_\delta$ is used again in 13.6 ("$\mathbb Q$ is not $G_\delta$") |
| converges uniformly; Weierstrass M-test | Prerequisite problem before 11.6 (`prep-uniform-limits`) | for real functions on a set or a space; Analysis Book I owns uniform convergence in metric spaces |
| saturation $R[C]$, class $R[x]$, closed equivalence relation | 11.8 (lead) | |
| separable metrizable, locally finite (indexed family), refines / refinement, open refinement, paracompact, support $\operatorname{supp}f$, partition of unity, subordinate | Ch. 12 Definitions | metrizable, equivalent metrics, embedding, regular, normal, Urysohn function, Hilbert cube recalled (italics), not redefined. Paracompact does **not** include Hausdorff (Munkres), with a note on other conventions |
| admissible pair $(n,m)$ ($\overline{B_n}\subseteq B_m$) | 12.2(b) | local to 12.2 |
| universal (for separable metric spaces) | 12.2(d) | informal, italic |
| Cantor set | 12.3(c) | defined as the image of $x\mapsto\sum2x_n3^{-n}$ |
| shrinking (of a cover) | Bridge before 12.5, 12.5(c) | bold in the Bridge |
| centers for $(\alpha,n)$ | 12.6 (lead) | Rudin's construction |
| σ-locally finite (countably locally finite), locally metrizable, topological $n$-manifold | Exit 12 | manifold = Hausdorff, second countable, locally Euclidean (Munkres) |
| compact neighborhood, base of compact neighborhoods, $C_c(X)$ (continuous functions with compact support), σ-compact, exhaustion, hemicompact | Ch. 13 Definitions | locally compact and LCH recalled from the book's conventions (§2 of the outline: one compact neighborhood per point); support recalled from Ch. 12; $\operatorname{dist}(x,A)=d(x,A)$ (analysis-series notation), $\operatorname{dist}(x,\varnothing)=+\infty$ |
| $\ell^\infty$ (bounded real sequences, sup norm) | 13.1(d) | defined inline; Chapter 15 (15.4) uses it |
| one-point (Alexandroff) compactification $X^*$ | 13.2 (lead) | complements of compact *closed* subsets of $X$; compactifications in general: 15.1 |
| stereographic projection, Riemann sphere $\widehat{\mathbb C}$ | 13.2(c) | |
| proper map | 13.2(f) | preimages of compact sets compact (continuity included) |
| nowhere dense, Baire space | 13.6 (lead) | $G_\delta$ recalled from 11.4(f) |

## 6. Notation register

| Symbol | Meaning | First used |
|---|---|---|
| $\overline A$, $\operatorname{int}A$, $\partial A$ | closure, interior, boundary | Ch. 1 |
| $B(x,r)$, $\overline B(x,r)$ | open and closed balls | Ch. 1 |
| $x_n\to x$ | sequence convergence | Ch. 1 |
| $X\cong Y$ | homeomorphic | Ch. 1 |
| $\mathbb R_\ell$ | Sorgenfrey line | 1.1(c) |
| $(a,b)$, $(\leftarrow,b)$, $(a,\to)$, $(a,c]$ | intervals and rays in a total order | 1.5 |
| $x+1$ | immediate successor | T3(a) |
| $[0,\omega_1)$, $[0,\omega_1]$, $\omega_1$ | first uncountable ordinal | T3 |
| $e(t)=(\cos2\pi t,\sin2\pi t)$ | standard map onto $S^1$ | 1.3(b) |
| $\Delta$ | diagonal | 1.6(d) |
| $\prod_iX_i$, $\pi_i$ | product, projections | Ch. 2 |
| $X/{\sim}$, $X/A$, $[x]$ | quotients | Ch. 2 |
| $\bigsqcup_iY_i$ | disjoint union | Ch. 2 |
| $f|_A$, $1_X$ | restriction, identity | 1.3, 2.4 |
| $X\cup_fY$ | adjunction space | 2.5 |
| $\mathbb R/\mathbb Q$ | coset space (group quotient), not a collapse | 2.4(a) |
| $\operatorname{diam}$, $d(x,A)$ | diameter, distance to a set | Ch. 3 |
| $\pi_0(X)$, $\pi_0(f)$ | path components, induced map | 3.2(d) |
| $S^n$, $D^n$, $\mathring D^n$, $S^{-1}=\varnothing$ | spheres and disks | Ch. 3, 3.9 |
| $\mathbb{RP}^n$ | real projective space $S^n/\pm$ | 3.8(d) |
| $X^k$, $\Phi$, $M_g$ | skeleton, characteristic map, genus-$g$ surface | 3.9 |
| $(x_d)_{d\in D}$ | net | Ch. 4 |
| $\mathbf 1$, $\mathbf 1_F$ | all-ones point; indicator function | 4.1; Why nets and filters |
| $\mathcal P(X)$ | power set | Why nets and filters |
| $s_F$ | finite partial sum | 4.7 |
| $T_d$ | tail of a net at $d$ | Ch. 5 |
| $\mathcal N(p)$, $\mathcal F\to p$, $f_*\mathcal F$ | neighborhood filter, filter convergence, pushforward | Ch. 6 |
| $\mathcal N^*_E(a)$ | punctured neighborhood filter | 6.3 |
| $(x_{\phi(e)})_{e\in E}$ | subnet | Ch. 7 |
| $\mu_{\mathcal U}$ | two-valued measure of an ultrafilter | 8.7 |
| $\lim_{\mathcal U}x_n$ | ultralimit | 8.8 |
| $\beta D$, $\widehat A$, $\iota$, $\bar f$, $e_n$ | ultrafilter space, hat sets, principal embedding, extension, principal ultrafilter at $n$ | 9B, 9.9, 9.10 |
| $\chi_{\mathcal U}$ | indicator of an ultrafilter in $\{0,1\}^{\mathcal P(D)}$ | 9.8 |
| $S(P)$, $\operatorname{mesh}(P)$, $\le'$ | Riemann sum, mesh, mesh preorder | 10.3 |
| $C(X)$, $C(X,[0,1])$ | continuous maps into $\mathbb R$, into $[0,1]$ | Ch. 11 Definitions |
| $[0,1]^J$ | cube | Ch. 11 Definitions |
| $\mathbb R_K$, $K=\{1/n\}$ | K-topology on $\mathbb R$ | 11.1(d) |
| $E$, $Q$, $U_S$, $V_S$ | closed discrete set, countable dense set, separating sets in Jones's lemma | 11.3(a) |
| $L$ | antidiagonal $\{(x,-x)\}$ | 11.3(c) |
| $T$, $T^*$, $Z$ | Tychonoff plank, deleted plank, $\{0\}\cup\{1/n\}$ | 11.3(d) |
| $\mathcal D$, $\mathcal D_n$, $r^\pm$, $U_r$ | dyadic rationals in $[0,1]$, levels, neighbors, Urysohn family | Bridge before 11.4, 11.4(a) |
| $d(A,B)$ | $\inf\{d(a,b):a\in A,b\in B\}$ | 11.5 |
| $\theta(t)=t/(1+\lvert t\rvert)$ | homeomorphism $\mathbb R\to(-1,1)$ | 11.6(c) |
| $e:X\to[0,1]^{C(X,[0,1])}$ | evaluation embedding | 11.7(b) |
| $R[C]$, $R[x]$, $\Gamma$, $\Gamma^t$ | saturation, class, graph of $\varphi$, transpose | 11.8 |
| $D_\infty$, $D$, $D_2$ | uniform, weighted sup, weighted sum metrics on $Q$ | Ch. 12 Worked example |
| $\bar d_n=\min(d_n,1)$; $D(x,y)=\sup_n\bar d_n(x_n,y_n)/n$; $D'$ | truncated metric; product metric; $\sum2^{-n}\bar d_n$ | 12.1(a) |
| $B_D(x,r)$ | ball for the metric $D$ | Ch. 12 Worked example, 12.1(a) |
| $Q=[0,1]^{\mathbb N}$ | Hilbert cube (letter $Q$ as in 6.6(e)) | 6.6(e); Ch. 12 throughout |
| $g_{p,k}$ | tent functions on $\mathbb R$ | Bridge before 12.2 |
| $g_{n,m}$, $P$, $\rho$ | Urysohn functions of admissible pairs, set of admissible pairs, pulled-back metric | 12.2(b), (c) |
| $W_F$ | $Y\setminus f(K\setminus F)$ | 12.3(b) |
| $\operatorname{supp}f$ | support | Ch. 12 Definitions |
| $(\varphi_\alpha)$, $\psi_\alpha$ | partition of unity; unnormalized Urysohn functions | Bridge before 12.5, 12.5(d) |
| $V_{\alpha,n}$, $h_{\alpha,n}$ | Rudin's refinement; distance functions | Bridge before 12.6, 12.6 |
| $\mathcal B_k$ | locally finite refinement of the $\tfrac1k$-balls | Exit 12(a) |
| $C_c(X)$ | continuous real functions with compact support | Ch. 13 Definitions |
| $\operatorname{dist}(x,A)$ | distance to a set ($=d(x,A)$); $+\infty$ for $A=\varnothing$ | Ch. 13 Definitions (convention from 12.6(e)) |
| $\ell^\infty$, $\Vert x\Vert _\infty$, $e_k$ | bounded sequences, sup norm, unit sequences | 13.1(d) |
| $X^*$, $\infty$ | one-point compactification, the added point | 13.2 |
| $\sigma$, $\tau$, $N$ | stereographic projection, its inverse, north pole | 13.2(c) |
| $\widehat{\mathbb C}$ | Riemann sphere | 13.2(c) |
| $f^*$ | extension of a proper map to $X^*\to Y^*$ | 13.2(f) |
| $H_i$, $g_i$, $h_i$, $g$ | compact pieces, Urysohn functions, partition functions, $\sum g_i$ | Bridge before 13.4, 13.4 |
| $\delta(x)=\operatorname{dist}(x,\mathbb R^d\setminus\Omega)$; $K_n$ | boundary distance; explicit exhaustion | Worked example before 13.5, 13.5(b) |
| $E_n$ | irrationals with a box of size $1/n$ in $U$ | 13.6(e) |

## 7. Forward references

| Promise (text) | Made in | To be delivered in | Delivered? |
|---|---|---|---|
| Sequences cannot see the end of $[0,\omega_1)$ (Problems 4.6 and 7.8) | T3 Checkpoint | 4.6, 7.8 | yes (I-2: 4.6(b), 7.8(f)); verified and linked I-3 |
| Net/filter closure descriptions (4.2, 6.4) | Ch. 1 Core path | 4.2, 6.4 | yes (I-2; both start from 1.2(a)); verified and linked I-3 |
| Cofinite topology: a sequence of distinct points converges to every point (6.5(c)) | 1.6(c) | 6.5(c) | yes (I-2; 6.5(c) recalls 1.6(c) for T1); verified and linked I-3 |
| Nets and filters converge in an initial topology iff images do (6.7(a), E12 second half) | 2.1(e), Ch. 2 Core path | 6.7(a) | yes (I-2; net form added); verified and linked I-3 |
| Universal property 2.1(b) proved again with filters and nets in 6.7 (Three proofs) | Ch. 2 Core path | 6.7(b), (d) | yes; verified and linked I-3 |
| $q\times1_Z$ is a quotient map for LCH $Z$ (14.3(c)) | 2.4(c) | 14.3(c) | no (later chapter) |
| Traditional proofs of 3.4/3.5 revisited as Three proofs (7.5, 7.7, 7.9, 7.10, 9.1) | Ch. 3 Core path | 7.5, 7.7, 7.9, 7.10, 9.1 | yes (I-2; recall-and-compare edits); verified and linked I-3 |
| $[0,\omega_1)$ sequentially compact not compact (7.8); $\beta\mathbb N$ compact not sequentially compact (9.10) | 3.6(f) | 7.8, 9.10 | yes (I-2); verified and linked I-3 |
| Sorgenfrey line: normal (11.2(d)), square not normal (11.3), not metrizable (12.2) | 3.7(c) | 11.2(d), 11.3, 12.2 | yes (I-4: 11.2(d), normal, two proofs; 11.3(c), the square is not normal. I-5: 12.2(e)(ii), the Sorgenfrey line satisfies every hypothesis of 12.2 except second countability, and is not metrizable by 12.2(d); the text says "This completes the promise of 3.7(c)") |
| $\mathbb{RP}^n$ Hausdorff, second proof (11.8(b)) | 3.8(d) | 11.8(b) | yes (I-4: 11.8(b), through the closed relation $\Delta\cup\{(x,-x)\}$ and 11.8(a); also through the cell structure). Author confirmed (2026-12-08): 11.8(b) is written as a second proof (outline §5) |
| Every finite CW complex is Hausdorff (11.8(b)) | 3.9(e) | 11.8(b) | **Superseded (errata session, S1-3):** 3.9(e) now proves it directly (attaching cells to a Hausdorff space), and its text reads "Problem 11.8(b) gives a second proof, through normality". The Chapter 11 drafter should write 11.8(b) as a *second proof* of 3.9(e), not as "completing 3.9(d)" (outline §5, 11.8(b)). **Author confirmed (2026-12-08):** 11.8(b) is a second proof, through normality, ending with a short comparison with 3.9(e); outline §5 now says so, and 3.9(e) now reads "gives a second proof, through normality, and compares the two". Second proof: **yes (I-4)**: 11.8(b) (induction on skeleta with the closed relation $\Delta\cup\Gamma\cup\Gamma^t\cup(\varphi\times\varphi)^{-1}(\Delta)$), and the comparison with 3.9(e) is 11.8(c) |
| Sequences suffice with countable neighborhood bases (4.5) | Exit 3(b) | 4.5 | yes (I-2; 4.5(d) points back to Exit 3(b)); verified and linked I-3 |
| $e:[0,1)\to S^1$ repaired by the quotient $[0,1]/\{0\sim1\}$ (3.8(a)) | 1.3(b) | 3.8(a) | yes; verified I-3 |
| Pasting lemma as a final-topology statement (2.3(a)); used for paths (3.2) and gluing (2.5(c)) | 1.3(c), Ch. 1 Core path | 2.3(a), 3.2(a), 2.5(c) | yes; verified I-3 |
| Subspace topology identified as initial (2.1(d)) | Ch. 1 Definitions | 2.1(d) | yes; verified I-3 |
| Lebesgue-number computation run on any compact metric space (3.6(a)) | Bridge before 3.6 | 3.6(a) | yes; verified and linked I-3 |
| Nets detect continuity, used in 6.7(d) and 9.9(e); closure nets of 4.2 used in 6.4, 7.5(a), 7.9 | Ch. 4 Core path | 6.7(d), 9.9(e), 6.4, 7.5(a), 7.9 | yes; verified I-3 |
| 8.5 is the form of compactness used in 9.3 and 9.7; 6.6 is used in 7.5 and 9.3–9.4 | Ch. 6, Ch. 8 Core paths | 7.5, 9.3, 9.4, 9.7 | yes; verified I-3 |
| Partial sums as a subnet of the unordered-sum net, "in the language of Chapter 7" | 4.7(e) | Ch. 7 Definitions (Kelley subnets) | yes; verified I-3 |
| Exits 4–9 each announce the next chapter's topic | Exits 4–9 | Chs. 5–10 | yes; verified I-3 |
| Completed dictionary ("The completed table is in the Hints and Solutions file") | Why nets and filters | Hints and Solutions file (solutions batch for Chs. 4–10) | no (solutions stage) |
| Complete old-to-new *Nets and Filters* map "in the introduction to this volume" | Why nets and filters (opening note) | Introduction (final assembly); already published in `Topology-I-Exports-v1.md` | partly (exports file yes; introduction at final assembly) |
| "The Hints and Solutions file has a hint for every non-routine problem" | Why nets and filters (How to work) | Hints and Solutions file | no (solutions stage) |
| Back-references to CT 2.9, 4.2(d), 8.8(c), 12B prerequisite | 3.2(d), 2.5(c), 2.4(c), 3.6(a) | CT v3 (exists) | yes |
| Stone–Čech for Tychonoff spaces generalizes 9B; the two constructions compared (15.3) | Ch. 9 Core path | Ch. 15 (15.2, 15.3) | no (later chapter) |
| Tychonoff (9.3) used in Chapters 12, 14 and 15 (12.4, 14.5, 15.2) | Ch. 9 Core path | 12.4, 14.5, 15.2 | partly (I-5: 12.4(a), and 12.3(c) for $\{0,1\}^{\mathbb R}$; 14.5, 15.2 later) |
| Cauchy filters extended to uniform spaces; $\varepsilon$-small sets become entourages | Ch. 10 Core path, Exit 10 | Ch. 16 (16.3) | no (later chapter) |
| Null sets and Lebesgue measure owned by Analysis Book I | Background before 10.5 | Analysis Book I, Ch. 3 | external |
| Hilbert cube $[0,1]^{\mathbb N}$: metrizable (12.1), compact two ways (12.4) | 6.6(e) and Ch. 6 Core path (I-3D) | 12.1, 12.4 | yes (I-5: 12.1(b) and the Ch. 12 Worked example, which compares $D$-balls with the neighborhoods of 6.6(e); 12.4(a)–(b)) |
| Uncountable products are not metrizable, from the cube of 4.1 (12.1(c), via 4.5(e)) | Ch. 4 Core path, 4.1 bullet (I-3D) | 12.1(c) | yes (I-5: 12.1(c), two proofs: directly, generalizing 4.5(e), and through 4.5(e) by embedding $\{0,1\}^I$) |
| The nonprincipal ultrafilters on $\mathbb N$ are the new points of $\beta\mathbb N$ (Section 9B and Chapter 15) | Exit 7 (I-3D) | 9B (9.6–9.11), Ch. 15 | partly (9B yes; Ch. 15 later) |
| The third role of filters (constructing points) returns in Chapter 15: Stone–Čech for Tychonoff spaces, compared with $\beta D$ | Exit 9 (I-3D) | 15.2, 15.3 | no (later chapter) |
| Backward connections added to Part II exits: Exit 4 → Exit 3(b); Exit 5 → Ch. 1 neighborhood bases and 5.1; Exit 6 → 3.6(c); Exit 8 → 3.5(a)–(b) | Exits 4–6, 8 (I-3D) | Part I | yes (live links, verified I-3D) |
| Part headings for Parts I–III, and "Why nets and filters" as the Part II opening page | Author decision 7 (I-3D) | Final assembly I-19 (see §13) | no (I-19) |
| Part III references in Parts I–II written as plain text (2.4(c) → 14.3(c); 3.7(c) and Ch. 3 Core path → 11.2(d), 11.3, 12.2; 3.8(d), 3.9(e) → 11.8(b); Ch. 9 → 15.3; Chapter 16; added by I-3D: 6.6(e) → 12.1, 12.4; Ch. 4 Core path → Chapter 12; Exits 7, 9 → Chapter 15) | Chs. 2, 3, 4, 6, 7, 9, 10 | editor of Part III / assembly | I-3: kept as plain text (targets not yet drafted); Part I→Part II references are now live links. I-4: the Chapter 11 targets now exist (11.2(d), 11.3, 11.8(b) in `chapters/Topology-Through-Problems-I-Ch11-v1.md`); the Part III editor (I-10) may convert the references to them in 3.7(c), the Ch. 3 Core path, 3.8(d) and 3.9(e) to live links |
| Locally compact Hausdorff spaces are completely regular (13.3; also from 13.2 and 11.7(c)) | 11.7(a), Ch. 11 Core path | 13.3 | yes (I-6: 13.3(d), two ways: 13.3 with $K=\{x\}$; and $X\subseteq X^*$ with 11.7(c); the text says "This keeps the promise of 11.7(a)") |
| Second countable regular spaces are normal; Urysohn's metrization starts from this | 11.2(c) | 12.2(a) | yes (I-5: 12.2(a)) |
| A countable family separating points from closed sets embeds $X$ in the Hilbert cube | 11.7(b) | 12.2(b), (c) | yes (I-5: 12.2(b)–(c), through the general form of 11.7(b); Bridge before 12.2) |
| Urysohn functions build a metric (metrization reverses 11.5) | 11.5(c), Ch. 11 Core path | 12.2 | yes (I-5: 12.2(c), explicit metric $\rho$; 12.2(e) closes with the comparison with 11.5(c)) |
| Stone–Čech as the closure of $e(X)$ in the cube | 11.7(c), Ch. 11 Core path | 15.2(a) | no (later chapter) |
| Urysohn's lemma used for the LCH form | Ch. 11 Core path | 13.3 | yes (I-6: 13.3(a) applies 11.4 to $\overline V$, 13.3(b) to $X^*$) |
| Rational and irrational points of the antidiagonal of $\mathbb R_\ell^2$ cannot be separated, once Baire is available (optional remark, "you can show") | 11.3(c) | 13.6 (Baire for LCH spaces, including $\mathbb R$) | yes (I-6: delivered in full as 13.6(e), with a guided proof; the text says "This part keeps the promise of 11.3(c)") |
| No retraction $D^2\to S^1$, so $S^1$-valued maps need not extend | 11.6(e) | Volume II (export E20) | external (Volume II) |
| The explicit Urysohn formula extends to topologies given by pseudometrics | 11.5(c) | Exit 16 | no (later chapter) |
| Hausdorff continuous images of compact metric spaces are metrizable | Exit 11(c) | 12.3(b) | yes (I-5: 12.3(b), with the sets $W_F$ of Exit 11(a)) |
| CW complexes with infinitely many cells (where the radial proof of 3.9(e) adapts) | 11.8(c) | Volume II | external (Volume II) |
| Tietze's theorem (E4) imported by Analysis Book I | Ch. 11 Core path | Analysis Book I, Chs. 2, 5 | external |
| Compact convergence metrized by a weighted sum of sup-distances (Worked example of Ch. 12: "compare Problem 14.2") | Ch. 12 Worked example | 14.2 | no (later chapter) |
| Problem 14.6(b) uses 12.3 to recover the metric Ascoli theorem; the diagonal argument of 12.4(b)(ii) is compared with the reader's Ascoli proof | Ch. 12 Core path, 12.4(c)(iv) | 14.6 | no (later chapter) |
| Shrinking of finite open covers in normal spaces (12.5(c), last paragraph) is used on a compact set in 13.4; 13.4 (E5) is the compact-set, finitely-many-functions form of 12.5(d) | 12.5(c), (d), Ch. 12 Core path | 13.4 | yes (I-6: 13.4(a) shrinks the cover $U_i\cap\overline V$ of the compact Hausdorff space $\overline V$ by the finite form of 12.5(c); 13.4(d)–(e) compare with 12.5(d)) |
| Exhaustions $K_m\subseteq\operatorname{int}K_{m+1}$ make σ-compact LCH spaces (e.g. open subsets of $\mathbb R^n$) paracompact via 12.5(e) | 12.5(e) | 13.5 | yes (I-6: 13.5(a)(iii), σ-compact LCH spaces are paracompact and normal; 13.5(b)(v) for open subsets of $\mathbb R^d$) |
| $\beta\mathbb N$ is not metrizable (third example of a non-metrizable compact Hausdorff space) | 12.3(c) | 15.5(c) | no (later chapter) |
| Weak-* unit ball of the dual of a separable Banach space is metrizable, by 12.3(a) | Ch. 12 Core path, 12.3(a) | Analysis Book III, Ch. 16 | external |
| Smooth partitions of unity (bump functions in place of Urysohn functions) | 12.5(d), Exit 12(c) | *Category Theory Through Problems* 12I (exists) | yes (external, existing) |
| Manifolds (metrizable, paracompact, partitions of unity) used in Volume II | Exit 12(c), Ch. 12 Core path | Volume II | external |
| Part III references in Ch. 12 to Chs. 13–15 written as plain text (13.4, 13.5, 14.2, 14.6, 14.6(b), 15.5(c)) | Ch. 12 | editor of Part III (I-10) | I-5: plain text (targets not yet drafted); I-10 may convert to live links. I-6: the Chapter 13 targets (13.4, 13.5) now exist; also Ch. 11's references to 13.3 and 13.6 (11.3(c), 11.7(a), Ch. 11 Core path) |
| One-point compactification is the smallest Hausdorff compactification; compactifications in general | 13.2 (lead), Ch. 13 Core path | 15.1(a)–(b) | no (later chapter) |
| $\mathbb N^*$ compared with $\beta\mathbb N$ (one added point versus many; $\beta\mathbb N$ not metrizable) | 13.2(d) | 15.5(c), Ch. 15 | no (later chapter) |
| Metric of compact convergence $\sum2^{-n}\min(1,\sup_{K_n}\lvert f-g\rvert )$ built from the $K_n$ of 13.5 | Ch. 13 Core path, 13.5(c), Exit 13(d) | 14.2 | no (later chapter) |
| Evaluation continuous and $q\times1_X$ quotient for LCH $X$; converse of Ascoli for LCH $X$ | Exit 13(d) | 14.3, 14.5 | no (later chapter) |
| The "doubled radius" lemma of 13.1(c) in $\mathbb R^d$ generalized to uniform spaces | 13.1(c) | 16.2(a) | no (later chapter) |
| Riesz's lemma (locally compact normed spaces are finite-dimensional); open mapping theorem for polynomials; complete-metric Baire; Lusin, density of $C_c$ in $L^p$; Riesz–Markov; Montel; Cauchy estimates | 13.1(d), 13.2(f)(iv), 13.6(a), (c), 13.3, 13.4, 13.5(b)(v), Exit 13(d) | Analysis Books I–III | external (pointers only; nothing in this book uses them) |
| Part III references in Ch. 13 to Chs. 14–16 written as plain text (14.2, 14.3, 14.5, 15.1, 15.1(b), 16.2(a)) | Ch. 13 | editor of Part III (I-10) | I-6: plain text (targets not yet drafted) |

## 8. Choice log

| Problem | Form of choice (Zorn, well-ordering, dependent or countable choice) |
|---|---|
| T1 | Zorn |
| T2(c)–(d) | countable choice (a sequence of enumerations) |
| T3(b) | well-ordering (an uncountable well-ordered set) |
| T3(c) | countable choice, through T2 |
| 2.2(e) | full choice: a product of nonempty sets is nonempty (closure of a product) |
| 3.1(b) | full choice: a base point in an arbitrary product |
| 3.6(d) | dependent choice (sequence with pairwise distances ≥ ε) |
| 3.6(e) | countable choice (finite $1/k$-nets; points witnessing no Lebesgue number) |
| 3.7(a) | countable choice (points in basic sets; members of cover) |
| 3.7(b) | countable choice (countable subcovers, centers) |
| 3.7(c) | countable choice (Lindelöf property of $\mathbb R_\ell$) |
| Exit 3(b) | countable choice (one point in each $B(x,1/n)\cap A$) |
| 4.1(b), 4.4(a), 4.7(b) | countable, through T2 (countable unions of countable/finite sets); not listed by NF, flagged by I-2 |
| 4.5(b), (c) | countable (one point in each $V_n$); NF list |
| 4.6(b), 7.8(b), 7.8(f) | countable, through T3(c) (strict upper bounds of countable sets); flagged by I-2 |
| 6.3(d), (e) | countable (points $x_n\in B_n\setminus g^{-1}(W)$); flagged by I-2 |
| 7.7(b) | full choice (a preimage of each term of a net); NF list |
| 8.3(a) | Zorn; NF list |
| 8.4(b)–(e), 8.5(b), 8.6(a), 8.8 (lead), 8.8(e) | Zorn, through 8.3. The 8.8 lead tag (erratum S3-1) is for the *existence* of the nonprincipal $\mathcal U$; given $\mathcal U$, 8.8(a)–(d) use no choice. 8.7(b) is a conditional statement about a given nonprincipal ultrafilter and stays untagged. Convention confirmed by the author (2026-12-08; §0): the 8.8 lead tag stays, and no further lead tags are added |
| 9.2(a) | Zorn; 9.2(b) choice function (a point outside the cylinders in each factor); NF list |
| 9.3(a), 9.4(a) | Zorn through 8.5/8.6, plus a choice function for coordinate limits (avoidable for Hausdorff factors, 9.3(c)); NF list for 9.3 |
| 9.7(b), 9.9(d), 9.10(b), 9.11(b) | Zorn, through 8.5 (the direction "every ultrafilter converges ⇒ compact"); 9.7 avoids Tychonoff, not the ultrafilter lemma. 9.9(d) and 9.11(b) inherit it through the compactness of $\beta D$ (9.7); tags added by the errata session (S4-2). 9.9(a)–(c) remain choice-free |
| 9.8(c) | through 9.3 |
| 10.2 | countable; NF list. 10.3(b) inherits it through 10.2, now tagged in the text and named in the choice list of "Why nets and filters" (erratum S4-2). For $\mathbb R$ it is avoidable (lim sup of the Cauchy net, as in 7.10(c)); the S4 solution of 10.2(c) says so |
| Choice-free by design in Part II | 4.2 (pairs), 5.4, 7.2(b), 7.3 (triples), 7.4, 7.5, 7.9(e), 9.5 (the point of the problem), 9.9(a)–(c) |
| 6.6(e) | none (the neighborhood base at $x$ in $[0,1]^{\mathbb N}$ is explicit; only finitely many radii are compared). The remark that sequences then suffice goes through 4.5(b)–(c), which use countable choice |
| 11.2(d), first proof | countable, through 3.7(c) (the Lindelöf property of $\mathbb R_\ell$) |
| 11.3(a) | a choice function on $\mathcal P(E)$ (one pair $U_S$, $V_S$ for each $S\subseteq E$) |
| 11.3(d), 11.4(f), Exit 11(b) | countable, through T3(c) (a strict upper bound of countably many $\alpha_n$; the $\alpha_n$ themselves are taken least, so no choice) |
| 11.4 | dependent choice (the level-by-level construction of the $U_r$, 11.4(d)). The text does not claim that Urysohn's lemma is equivalent to DC |
| 11.5(a) | dependent, through 11.4 |
| 11.6(a)–(c) | dependent, through 11.4 (each correction depends on the previous residual); none for metric $X$ (explicit functions of 11.5(b)), as 11.6(e) asks |
| 11.6(e) | a choice function, for infinite $J$ (one extension of each coordinate of a cube-valued map) |
| 11.7(a) | dependent, through 11.4 (normal ⇒ completely regular); subspaces and products: none |
| 11.7(c) | Zorn, through 9.3 ("only if": the cube is compact); dependent, through 11.4 ("if") |
| Choice-free by design in Ch. 11 (noted in text) | 11.1(b) (finitely many choices); 11.2(b) (through 3.4(a)); 11.2(c) (given the Lindelöf property: one subcover, no choice function); 11.2(d), second proof (least $n$); 11.3(b) (Cantor); 11.5(b) (explicit formula); 11.7(b) (uses all of $C(X,[0,1])$; compare 4.2(c)); 11.8 (closed projection 7.5, 11.2(b)); prerequisite before 11.6 |
| 12.1(c), direct proof | a product of nonempty sets is nonempty (a point $p$); countable (one basic set in each $V_k$; T2) |
| 12.1(c), proof through 4.5(e) | a choice function (two points $a_i\neq b_i$ in each factor) |
| 12.2(b)–(c) | countable (one Urysohn function for each admissible pair) and dependent (inside 11.4). The enumeration of admissible pairs uses T2(a), no choice |
| 12.3(a) | "if": through 12.2 (countable, dependent); "only if": countable, through 3.7(b) |
| 12.3(c)(ii) | countable, through T3(c) (via 11.4(f)) |
| 12.4(a) | Zorn, through 8.5 (9.3); no coordinate choice function, since $[0,1]$ is Hausdorff (9.3(c)) |
| 12.4(b) | none for sequential compactness (canonical bisection, least indices); countable in (iii), through 3.6(e) |
| 12.5(c) | a choice function on $\mathcal C$ (an index $\alpha(C)$ for each $C$); none if the index set is well-ordered |
| 12.5(d) | a choice function (one Urysohn function for each $\alpha$), dependent (11.4), and those of 12.5(c) |
| 12.5(e) | countable (one finite subcover for each stage $m$); none for compact spaces |
| Exit 12(a) | through 12.6 (a well-ordering of each cover by $\tfrac1k$-balls) |
| 12.6 | well-ordering of the cover (lead); nothing else (centers are all admissible points, $n$ taken least). None for a cover indexed by $\mathbb N$ (12.6(f)) |
| 13.3(a), (b) | dependent, through 11.4 |
| 13.4(b) | dependent, through 13.3 and 11.4 (finitely many functions, so no further choice); 13.4(a) none (finite shrinking, or all admissible $W$) |
| 13.5(a)(i) | dependent (one finite subcover at each stage, depending on $K_n$) |
| 13.5(d)(ii) | countable, through T3(c) (bound of countably many bounded compact sets; the bounds themselves taken least) |
| 13.6(a) | dependent (the nested $V_n$); none for second countable $X$ (first basic set in an enumeration) and for $\mathbb R$ (Bridge before 13.6) |
| Exit 13(b) | dependent, through 11.6 and 11.4 |
| Choice-free by design in Ch. 13 (noted in text) | 13.1(c) (all admissible $W$); 13.2; 13.3(c) explicit formula; 13.4(a); 13.5(b)–(c) (explicit exhaustion, contrasted with 13.5(a)(i)); 13.5(d)(i) (first rational in an enumeration); 13.6(c)–(e) beyond (a) for $\mathbb R$, which is choice-free |
| Choice-free by design in Ch. 12 (noted in text) | 12.1(a)–(b); 12.2(c) enumeration; 12.3(b) given a countable basis of $K$ (countably many finite unions, explicitly enumerated); 12.4(b)(i)–(ii); 12.5(a), 12.5(b) (all admissible $U$); 12.6(e) given 12.6(a)–(d) (distance functions in place of Urysohn's lemma) |
| Choice-free by design (noted in text) | 2.2(b) openness of projections; 3.4(a) separation lemma; 3.5(a)–(b) tube lemma and products; 3.6(c); 3.7(c) non-second-countability; T2(b) |

## 9. Changes to the outline

| Session | Change | Reason |
|---|---|---|
| I-1 | Exit problems formatted `**Exit N [title] ★★**` with anchors `exit-1`, `exit-2`, `exit-3` (new anchor type) | Outline requires an Exit problem per chapter and the ledger registers exits; the style guide requires stars and anchors |
| I-1 | Subspace topology and $X\times X$ basis defined in Ch. 1 (Definitions; 1.6(d)) | 1.3(b), 1.4(c), 1.6(d) need them before Ch. 2; 2.1(d) still identifies them as initial |
| I-1 | 1.1(c): Sorgenfrey line introduced as a test case; 1.1(d) added: metric balls form a basis, metric subspaces = topological subspaces | Needed by 1.4, 1.5(c), 3.7(c) |
| I-1 | 1.3(a) also asks for composites and restrictions; 1.3(c) added: pasting lemma | Needed for concatenating paths (3.2) and gluing (2.5(c)) |
| I-1 | 1.4(d) adds the arctan metric and that $\overline B$, boundedness, completeness change under equivalent metrics | Concrete test case for 'not topological'; used in Exit 1(c) |
| I-1 | 1.5 generalized to arbitrary total orders (subbasis of open rays); NF 0.6's least-element description kept as a special case; (d) added: initial segments carry the order topology as subspaces | 1.5(c) needs $\mathbb R$, which has no least element; (d) justifies treating $[0,\omega_1)\subseteq[0,\omega_1]$ in Ch. 4/7 |
| I-1 | T3(d) added: $[0,\omega_1]$ well-ordered, $\omega_1$ not a sup of a countable set; NF 0.6 Checkpoint moved after T3 | Makes the definition of $[0,\omega_1]$ a problem part; keeps NF content |
| I-1 | 2.1(e): forward reference replaced by the sequence version (provable now) plus the pointer to 6.7(a) | Every part should be a task |
| I-1 | 2.2(a) adds finite products = box = Euclidean on $\mathbb R^n$; 2.2(b) adds non-closed projection; 2.2(c) adds closed equalizer set; 2.2(e) flags choice | Needed in 3.5(d) and Exit 2; choice flagging |
| I-1 | 2.3(a) recovers the pasting lemma; 2.3(b) adds descent and bijective quotient = homeomorphism; 2.3(d) adds saturated open/closed restrictions and a concrete failure | Used in 2.4(b), 3.8, 3.9 |
| I-1 | 2.4(c): 'state only' replaced by a proof of the open-map case plus a Challenge part with the CT 8.8(c) construction | Avoids an unproved, uncited result (style guide check 5) |
| I-1 | 2.5(a) adds that $X$ embeds as a closed subspace and $Y\setminus A$ as an open one | Used in 3.9(a),(c) |
| I-1 | 3.1(a) adds the $\{0,1\}$-valued characterization; 3.1(c) adds the converse (connected subsets of $\mathbb R$ are intervals); 3.1(d) adds fixed points | Standard tools; used in 3.2 |
| I-1 | 3.2(c) adds: open subsets of normed spaces are locally path-connected; components of open subsets of $\mathbb R^n$ countable; 3.2(d) adds $\mathbb R\not\cong\mathbb R^2$ | Feeds E13 and 3.3; concrete test case |
| I-1 | 3.3(a) proved for normed spaces (stronger than E13); 3.3(b) uses cubes instead of balls; 3.3(c) added | Axis-parallel moves can leave a Euclidean ball; hypotheses shown necessary |
| I-1 | 3.4(a) adds the choice-free separation lemma | Needed for (a)–(c); flags no-choice route |
| I-1 | 3.6 outline part (c) split into (c)–(e), outline (d) becomes (f) with a choice/metric table; Bridge added before 3.6 | Three implications each need their own guided step and choice flag |
| I-1 | 3.7(c) adds: $\mathbb R_\ell$ not metrizable (from 3.7(b)) | Immediate and useful for 12.2 |
| I-1 | 3.9 parts reordered: (a) attaching/CW, (b) compact, (c) characteristic maps and closures, (d) cell structures, (e) Hausdorff forward reference with a non-Hausdorff quotient | Cell structures in (d) use compactness (b) and 3.4(c); closure equality needs Hausdorff |
| I-1 | Cross-references to chapters outside this file written as plain text (e.g. 'Problem 6.7(a)'), not links | Targets do not yet exist; links would fail check 1. Editor (I-3) and assembly may convert them |
| I-1 | No *(NF x.y)* provenance tags in the book text | Mapping table in the introduction carries provenance; tags listed in the notes |
| I-2 | NF Introduction → section "Why nets and filters" (anchor `why-nets-and-filters`, new anchor type) at the start of Ch. 4, before Ch. 4's Core proof path. Kept: thesis and five senses, three-proofs table, roadmap, dictionary, short course, choice list, references (as "Sources"). "This book" → "this part" | Integration rule (iii); the anchor is needed for links from 10.6, 10.7. **To move** to the Part II opening page at final assembly (author decision 7; §13) |
| I-2 | NF Introduction's Prerequisites and Conventions trimmed to pointers to Part I (neighborhood, continuity, Hausdorff, compactness conventions are Part I's); $\mathcal P(X)$, $\mathbf 1_F$, filter/refinement and Kelley conventions kept | No silent redefinitions (§9 rule 4) |
| I-2 | "How to work": NF's ★ (= harder) replaced by an explicit skip list (5.5, 7.6, 9.2, 9.5, 9.8, 10.5 and *(Harder.)* parts), keeping "but not 7.3 and 8.6" | Stars now mean difficulty; NF problem-level ★ became ★★★ per the outline table, NF part-level ★ became *(Harder.)* (4.7(c), 8.8(e), 9.11(b)) |
| I-2 | Short course: "three proofs problem from each of Parts 4 and 6" → "multiple-proof problem from each of Chapters 7 and 9"; added a sentence asking short-course readers to read 6.7(a) | Ch. 9 has Four proofs; NF's short course omits NF 3.7 = 6.7, which is now Core and export E12. **Superseded by I-3D** (author decision 8): 6.7 is now off the omission list |
| I-2 | Added a "Core proof path for Part II" paragraph to Why nets and filters, and a `## Core proof path` to each of Chs. 4–10 | Outline §3 chapter skeleton; outline Part II core path |
| I-2 | Section headings: `## 9A. Products of compact spaces` (`section-9a`), `## 9B. Ultrafilters as points` (`section-9b`), **new** `## 10A. Cauchy filters, Riemann sums, and convergence spaces` (`section-10a`), `## 10B. What each language is for` (`section-10b`) | Outline names 9A, 9B, 10B; a 10B without 10A would read oddly |
| I-2 | Chapter 9 Checkpoint: "The last part shows" → "The last chapter shows"; Ch. 8 Checkpoint: "The two capstones" → "The two sections of Chapter 9" | NF "Part 6. Two capstones" is now Chapter 9 with the outline's title |
| I-2 | One-line Exits 4–10 added after each Checkpoint, format `**Exit N [title] ★**` + one sentence (no lettered part), anchors `exit-4`…`exit-10` | Integration rule (iv); I-1 exit format, shortened as the outline asks |
| I-2 | Problems without lettered parts in NF (1.2, 1.3, 2.3, 3.4, 3.6, 4.4, 5.5, 6.3, 6.7, 7.2, E.1, E.3) given lettered parts: NF sentences kept verbatim as lead or split at sentence boundaries; guided steps added in 4.2(a)–(b), 4.3(a)–(b), 6.4(a)–(b), 7.4(a)–(c), 10.2(a)–(b) | Style guide §4 (every problem in parts) and §6 (guided proofs) |
| I-2 | Bridges added before 7.3 (subnet from a refinement, on $0,1,0,1,\dots$) and 8.6 (why universal subnets cannot be subsequences); Worked example added in Ch. 6 (three filters at 0 pushed along the sign function) | §9 rule 2 (Bridge before each ★★★ Core) |
| I-2 | Recall-and-compare edits: 7.5(c) (tube lemma 3.5(a), wording from the outline); 7.10(a) (reread 3.5(c)); 9.1(a)–(b) (recall 3.5(b); content is (c)); 7.7 lead (3.4(a)); 7.9 lead, (c), (d) (traditional proofs are 3.4(a), (c), including the closed-map and homeomorphism facts that Part I already proved) | Integration rule (v); the outline's edits table plus 7.9(c)–(d), which Part I's 3.4(c) also already proves |
| I-2 | Further recall edits (no new statement): 4.5 lead and (d) (countable neighborhood base, continuity at $p$, metric case = 3.7(a)); 6.5(c) (cofinite T1 = 1.6(c)); 6.6(d) (box topology, Ch. 2); 6.7 lead and (c) (initial topology = 2.1; special cases = 2.1(d)); 7.5 lead (closed map, Ch. 2); 7.8 lead (sequentially compact, Ch. 3); 9.2 lead (subbasis = 1.1(b), "subbase" kept as an alternative name); 9B Definitions (basis, dense, embedding recalled; only "clopen" defined); 10A Definitions (diameter recalled) | §9 rule 4: do not silently redefine Part I terms |
| I-2 | 6.7(a) also states the net version, and is bold as export E12 (second half); 6.7(d) cites 2.1(b) as the traditional proof (NF cited 0.1(c), product-only), with 2.2(c) for products | E12 requires "nets and filters converge iff their images do" |
| I-2 | 9.3: Tychonoff statement in bold and tagged *(Export E11.)* | Export marking |
| I-2 | 6.3(b): "$X=[-\infty,+\infty]$" → "with its order topology, 1.5" | The topology on the extended line was undefined |
| I-2 | 4.5(d) changed from "Show that every point of a metric space has a countable neighborhood base" to "Recall from 3.7(a) … and compare (b) with Exit 3(b)" | Already proved in Part I |
| I-2 | 8.8 lead: pointer "(8.3(b))" for the existence of a nonprincipal ultrafilter | Hypothesis made explicit |
| I-2 | Background paragraph before 10.5 defines null sets and a.e. convergence elementarily, and notes that (c) works for any set of functions containing indicators of intervals and 0 | Avoids an unproved import (style guide §10 check 5) without a new cited theorem; NF's sentence "uses Lebesgue measure" kept |
| I-2 | Choice tags *(Choice: …)* added throughout Part II, including uses NF did not list (4.1(b), 4.4(a), 4.6(b), 4.7(b), 6.3(d)–(e), 7.8(b), (f), and the uses through 8.3); the NF choice list kept and extended in Why nets and filters | Part I convention; outline §2 "flag every use" |
| I-2 | Outline's renumbering example "0.2(d) → 3.4(d)" corrected to 3.4(b) (in 9.9(b)) | Part I put the $O\subseteq\overline O\subseteq V$ lemma in 3.4(b) |
| I-2 | Links to Part I anchors (in the Ch01–03 file) used as live links; links to Part III left as plain text | They resolve once Parts I–II are merged (checked against the union of both files) |
| I-2 | No *(NF x.y)* tags in the book text; the opening note of Why nets and filters states the rule NF Part $p$ → Chapter $p+3$ | As I-1 |
| I-3 | Merged `Ch01-03-v1.md` and `Ch04-10-v1.md` into `parts/Topology-Through-Problems-I-Part1-2-v1.md`, unchanged in order; no problem renumbered | Editor pass (outline §9) |
| I-3 | Plain-text cross-references from Part I to Part II converted to live links: T3 Checkpoint (4.6, 7.8); Ch. 1 Core path (4.2, 6.4, 1.2, 1.3); 1.6(c) (6.5); Ch. 2 Core path (2.1, 6.7); 2.1(e) (6.7); Ch. 3 Core path (3.4, 3.5, 7.5, 7.7, 7.9, 7.10, 9.1); Bridge before 3.6 (3.6); 3.6(f) (7.8, 9.10); Exit 3(b) (4.5) | Targets now exist in the same file (I-1's change "plain text" reversed for Part II targets only) |
| I-3 | Ch. 2 Definitions: added *closed embedding* and *open embedding* | Used in 2.5(a) and 3.9(a) without a definition |
| I-3 | 9B Definitions: added *dense embedding* | Used in 9.6(c) without a definition |
| I-3 | Ch. 8 Core path: "**Two proofs:**" bullet now begins "none labeled in this chapter", then names 8.2(c) and 8.6(c) | 8.2 is not a Two proofs problem; matches the "none in this chapter" bullets of the other chapters |
| I-3 | 2.4(c): "which uses the same set" → "which uses the same construction" (CT 8.8(c)) | I-1's notes say the coordinate order is swapped relative to CT 8.8(c) |
| I-3 | 10.5(c) restated: no topology in which a sequence converges to $f$ exactly when it converges to $f$ almost everywhere | Erratum: the original wording ("whose convergent sequences are exactly the a.e. convergent ones") does not fix the limits, and the guided route (10.5(a)) needs them; see errata log |
| I-3D | Defined terms set in **bold** at the point of definition throughout Parts I–II: the Definitions paragraphs of the toolkit and Chs. 1–3 (italic → bold, except the pointers "Sorgenfrey line" and "order topology", which are defined in 1.1(c) and 1.5); the choice forms in the toolkit's Starting point; T3(a) immediate successor; 1.4(d) equivalent metrics; 1.5 open rays; 3.3 segment, polygonal path, polygonally path-connected; 3.9(a) attaching an $n$-cell; 3.9(c) characteristic map, open cell; Exit 1(c) topological; Exit 3(c) cocountable topology. Part II: refines, finer than, strict refinement (Why nets and filters); preorder (Ch. 4); principal filter, Fréchet filter (Ch. 5); generates (5.1(a)); two-valued measure (8.7); dense embedding (9B); tagged partition, Riemann sum, mesh (10.3); open (10.4); null, almost everywhere (Background before 10.5); $\varepsilon$-small (Exit 10). Italics kept for emphasis, recalled terms (4.5, 7.8, 10A, Conventions), alternative names ("subbase", "proper"), the lemma name "separation lemma", and 2.1(a)'s "initial topology" (defined in the Ch. 2 Definitions) | Author decision 3 |
| I-3D | Ch. 3 Definitions: the convention "$\varnothing$ is connected" stated explicitly (Munkres; other authors exclude it), with $\varnothing$ path-connected vacuously, and where it matters: components and path components are nonempty, $\varnothing$ has no components and $\pi_0(\varnothing)=\varnothing$, 3.1(c) is exact ($\varnothing$ is an interval), 3.1(b) includes an empty factor. 3.1(b): one sentence added (empty factor). 3.2(d): two questions added ($\pi_0(\varnothing)$, $\pi_0(\{p\})$; nonempty path-connected iff $\pi_0$ has one element). 3.2(c) and 3.3(a) (E13) untouched | Author decision 2 |
| I-3D | Exits 4–9: one connection added to each, keeping the one-sentence form: Exit 4 → Exit 3(b); Exit 5 → neighborhood bases of Ch. 1 are filter bases (5.1); Exit 6 → subsequences, 3.6(c); Exit 7 → 9B and Chapter 15 ($\beta\mathbb N$); Exit 8 → tube lemma 3.5(a)–(b), compare; Exit 9 → Chapter 15. Exit 10 already pointed to Chapter 16 and is unchanged | Author decision 4 |
| I-3D | Core proof paths: bullets added for 4.1 (Ch. 4), 5.1 (Ch. 5), 6.4 and 6.5 (Ch. 6), 7.2 (Ch. 7), 8.4 (Ch. 8), with live links; labels unchanged. "Core proof path for Part II" (Why nets and filters) keeps the outline's list and adds a sentence naming the six | Author decision 5 (deviation from outline §5's Part II path, which lists only the main sequence) |
| I-3D | Short course: 6.7 removed from the omission list; the sentence "Read the statement of 6.7(a) even on this route…" replaced by "Keep 6.7, which *Nets and Filters* omitted from its short course: it is a Core problem, and its part (a) is the net and filter half of export E12…" | Author decision 8 (supersedes I-2's change) |
| I-3D | 6.6(e) added at the end of 6.6: the Hilbert cube $Q=[0,1]^{\mathbb N}$ (sequences converge iff coordinatewise; $e^{(k)}\to0$, not uniformly, not in the box topology, compare (d); a countable neighborhood base, so sequences suffice by 4.5; contrast 4.1, 4.5(e); plain-text pointers to 12.1, 12.4). Ch. 6 Core path bullet for 6.6 gains one sentence pointing to (e) and Chapter 12 | Author decision 9; outline §4 running example 4 |
| I-3D | 10.7(b): "clearly" kept (original *Nets and Filters* question) | Author decision 9 |
| I-3D | 4.5: no change (NF wording kept, "Recall from Chapter 1 …", pointer to 3.7; 4.5(d) recalls 3.7(a)) | Author confirms I-1's question |
| I-3D | 2.4(c): no change (Challenge proof kept; no cited theorem); Part II's extra choice tags, the added lettered parts and the 10A heading: no change | Author decisions 1 and 6 |
| Errata (Parts I–II) | 2.1(d): parenthesis after the (unchanged) bold export sentence: for products the statement is the Chapter 2 definition; check that the finite intersections of $\pi_1^{-1}(U)$, $\pi_2^{-1}(V)$ are the sets $U\times V$ of 1.6(d) (compare 2.2(a)) | Erratum S1-1 |
| Errata (Parts I–II) | 3.8(b): "For $n\ge1$, show that $D^n/S^{n-1}\cong S^n$", plus the question why $n=0$ is excluded | Erratum S1-2 (false for $n=0$); outline §5's 3.8(b) has no $n\ge1$ |
| Errata (Parts I–II) | 3.9(e): retitled *(Hausdorff.)*; guided proof that attaching finitely many $n$-cells to a Hausdorff space gives a Hausdorff space (saturated open sets, radial thickening), hence every finite CW complex is Hausdorff; "11.8(b) gives a second proof, through normality". 3.9(c): "which by (e) is always the case". Ch. 3 Core path bullet for 3.9: "which are compact and Hausdorff" | Erratum S1-3 ($M_g$, $g\ge2$, had no route). **Deviation from outline §5:** 3.9 (outline's (d)) is no longer a forward reference to 11.8, and 11.8(b) becomes a second proof rather than "completing 3.9(d)" |
| Errata (Parts I–II) | 8.8 lead: tag *(Choice: Zorn, through 8.3(b), for the existence of $\mathcal U$; once $\mathcal U$ is given, parts (a)–(d) use no choice.)* | Erratum S3-1 |
| Errata (Parts I–II) | Tags added: 9.9(d) and 9.11(b) *(Choice: Zorn, through 9.7.)*; 10.3(b) *(Choice: countable, through 10.2.)*; "Why nets and filters", Conventions: the list of indirect countable-choice uses gains "[10.3](b) through [10.2]" | Erratum S4-2 |
| Errata (Parts I–II) | Background before 10.5: added that $[0,1]$ is not null, with a guided proof (enlarge to open intervals, compactness 3.5(c), chain of overlapping intervals); 10.5(c) gains one guiding sentence ("Apply (a) to $(f_n)$ and the limit $0$, and use that $[0,1]$ is not null"). Statement of 10.5(c) unchanged | Erratum S4-1 |
| Author decisions 2 (Parts I–II) | 5.5: rating ★★★ → ★★ in the part file's header, the register (§2) and the outline's NF star table (NF 2.5). Label (Extension), statement, skip list and short-course omission list unchanged | Author's answer to the errata pass's question on 5.5 ("Adjust the rating if it's not complex"): (a), (b) are immediate from 5.4, (c) needs one idea (the union of all index sets would contain every set), so ★★ by the style guide's definitions. **Deviation from outline §5 (NF star table), now recorded there** |
| Author decisions 2 (Parts I–II) | Outline §5: 3.9(d) "Hausdorff (forward reference to 11.8)" annotated as proved directly in the book's 3.9(e); 11.8(b) rewritten as a second proof, through normality (induction on skeleta with a closed attaching relation), ending with a short comparison with 3.9(e). Part file, 3.9(e): "(Problem 11.8(b) gives a second proof, through normality, and compares the two.)" (was "…through normality.)"). 3.8(d)'s pointer already said "second proof" and is unchanged | Author's answer: "Multiple expositions of the same thing is very instructive!" |
| Author decisions 2 (Parts I–II) | Choice tags: no change to the text. The 8.8 lead tag is kept; no tags added to 8.7(b), 9B or the Bridge before 8.6. Convention recorded in §0 and outline §11 item 7 | Author's answer: "We don't need to add Choice tag unless you think it helps"; the 8.8 tag helps (it marks (a)–(d) choice-free for 10.7) |
| Author decisions 2 (Parts I–II) | Outline §11 item 7 added: the three decisions | Record of the author's answers |
| I-4 | Definitions: "separates points from closed sets" and "separates closed sets" named; regular, normal, completely regular include T1 (as the outline says), with a note on other conventions. 11.4 and 11.6 stated for spaces that separate closed sets | Stronger than E2 and E4, which say "normal"; T1 plays no role in the constructions |
| I-4 | A ladder table (implications and the counterexample for each converse) and a Worked example (closed sets $\{n\}$, $\{n+1/n\}$ at distance $0$ in $\mathbb R$) after the Definitions | Concrete test case; sets up 11.2(a) and 11.5(b); cross-connections (standing preference) |
| I-4 | 11.1 reordered: (a) closed-neighborhood characterizations (with normal ⇒ regular ⇒ Hausdorff), then (b) subspaces and products of T1, Hausdorff and regular spaces. Added (c) closed subspaces of normal spaces are normal, and (d) $\mathbb R_K$, Hausdorff but not regular | The product proof in (b) uses (a); the ladder needs a Hausdorff, non-regular example; (c) is contrasted with 11.3(d) |
| I-4 | 11.2(b) also derives the 3.4(b) form; 11.2(c) notes that it reproves (b) and that second countable regular spaces are normal (for 12.2(a)); 11.2(d) adds a second, choice-free direct proof that $\mathbb R_\ell$ is normal | Multiple expositions (author, 2026-12-08); choice flagging |
| I-4 | 11.3 retitled "[Extension: normality is not preserved by products or subspaces]". Jones's lemma proved as an injection $\mathcal P(E)\to\mathcal P(Q)$, its choice flagged; the flagged $2^{\mathfrak c}>\mathfrak c$ is proved as Cantor's theorem in (b), with an injection $\mathcal P(\mathbb Q)\to\mathbb R$, so no Theorem (cited) is needed. (c) adds: $\mathbb R_\ell^2$ is not Lindelöf, and completely regular ⇏ normal. New (d): the deleted Tychonoff plank (open subspace of a normal space, not normal) | The outline asked to flag $2^{\mathfrak c}>\mathfrak c$; proving it is within reach and avoids a citation. (d) uses the running example $[0,\omega_1]$ and is used by the ladder, 11.7(a) and Exit 11(b) |
| I-4 | Bridge before 11.4: the dyadic rationals level by level, plus a computed example on $[0,3]$ and the converse (an Urysohn function gives a dyadic family $\{f<\tfrac{1+r}2\}$) | Outline Bridge; concrete test case |
| I-4 | 11.4(c): continuity through the subbasis of rays (1.3(a)(iii)). New 11.4(f): zero sets are closed $G_\delta$ sets; every closed subset of a metric space is a zero set; $\{\omega_1\}$ is not a zero set of $[0,\omega_1]$ | Shows that Urysohn's lemma cannot give $f^{-1}(0)=A$, which 11.5(c) compares; defines $G_\delta$ before 13.6 uses it |
| I-4 | 11.5(b): the Lipschitz constant $1/d(A,B)$ and its sharpness, the alternative $\min(1,d(x,A)/\delta)$, and the choice-free dyadic family | The outline's "compare Lipschitz bounds" needs a statement to compare |
| I-4 | Prerequisite problem "uniform limits and the M-test" (★, anchor `prep-uniform-limits`) and a Bridge "approximating in thirds" inserted before 11.6 | 11.6(b) needs uniform limits on a topological space; ★★★ Core problems get a Bridge |
| I-4 | 11.6 parts: outline (a) split into (a) one step and (b) the bounded case (E4, bold, with the $[a,b]$ form and the same bound); outline (b) → (c) (E4, bold, with the $(a,b)$ form); outline (c) → (d); new (e): hypotheses and choice (closed $A$ via $\sin(1/x)$; $\mathbb R^n$- and cube-valued maps extend; $S^1$-valued maps need not, pointer to Volume II, E20; DC, none for metric $X$) | Guided-proof granularity; statements stronger than E4 |
| I-4 | 11.7(a) adds normal ⇒ c.r. ⇒ regular (LCH ⇒ c.r. stays a forward reference to 13.3); 11.7(b) adds the converse, a general separating family $\mathcal F$ (the form 12.2 uses) and the choice-free remark; 11.7(c) adds "compact Hausdorff ⇔ closed subspace of a cube" (CT 12E prerequisite (d)) | Cross-connections to 12.2, 15.2 and the CT book |
| I-4 | 11.8(a) proves "$X/R$ Hausdorff ⇔ $R$ closed" (the converse added) in three guided steps, with tests 3.8(a) and 3.9(e). 11.8(b) as in outline §5, plus $\mathbb{RP}^n$ through the antipodal graph; the comparison with 3.9(e) is a separate part (c) | Author's decision (2026-12-08, multiple expositions); the comparison gets its own part |
| I-4 | Exit 11 [What closed maps preserve] ★★, anchor `exit-11`, multi-part (Part I shape): T1 and normality pass to closed images; Hausdorff, regular, c.r. do not (deleted plank); summary | Outline Exit question; the Part III exit shape is an open question (§12) |
| I-4 | Links to Parts I–II are live (they resolve in the union with the part file); references to Chapters 12–16 and Volume II are plain text | As I-1, I-2 |
| I-5 | Ch. 12 Definitions: locally finite (for indexed families), refinement, open refinement, paracompact (without Hausdorff, as Munkres; note on other conventions), support, partition of unity, subordinate (same index set), separable metrizable. Worked example: three metrics on $Q$ ($D_\infty$, $D$, $D_2$), with the $D$-balls nested against the neighborhoods of 6.6(e) | Outline gives no Definitions list for Ch. 12; the reader has forgotten Munkres Ch. 6, so every term is defined |
| I-5 | 12.1(a) guided as two basis comparisons, with questions on truncation, weights and the alternative $\sum2^{-n}\bar d_n$; 12.1(b) adds countable products and subspaces of metrizable spaces; 12.1(c) made precise ("T1 spaces with at least two points"; the outline's "nontrivial" is ambiguous: indiscrete factors make the claim true for trivial reasons, one-point factors make it false) and proved twice (directly; via 4.5(e)), with the remark that the cube of 11.7(b) is not metrizable in general | Statement precision; multiple expositions; cross-connection to 11.7(b) and 12.2 |
| I-5 | Bridge before 12.2: separating families; $[0,1)\to[0,1]^2$ separates points but not points from closed sets; tents $g_{p,k}$ embed $\mathbb R$ in $Q$ (a bounded, non-complete equivalent metric) | §9 rule 2 (Bridge before each ★★★ Core); concrete test case |
| I-5 | 12.2: outline (a)–(c) kept; (a) adds why normality (not just regularity) is needed; (c) adds the explicit metric $\rho$ and where T1 is used (two-point indiscrete space); new (d): second countable regular ⇔ subspace of $Q$ ⇔ separable metrizable (stronger than E6); new (e): hypotheses ($\mathbb R_K$ second countable Hausdorff; $\mathbb R_\ell$, delivering 3.7(c)'s forward reference; the Sorgenfrey plane) and the comparison with 11.5(c) | Stronger than required; delivers forward references; honest hypotheses |
| I-5 | 12.3(a) adds: compact metric spaces are closed subspaces of $Q$; Sierpiński space (Hausdorff needed). 12.3(b) proved through the sets $W_F$ of Exit 11(a), with the non-Hausdorff quotient of 11.8(a) as a test, and applied to $S^1$, torus, $\mathbb{RP}^n$, finite CW complexes. 12.3(c) adds the Cantor set, the surjection $\{0,1\}^{\mathbb N}\to[0,1]$, and $[0,\omega_1]$ (not metrizable: $\{\omega_1\}$ not $G_\delta$, 11.4(f)) | Answers Exit 11(c); cross-connections to Part I and the running examples |
| I-5 | 12.4(b) split into (i) choice-free bisection, (ii) diagonal subsequence via 6.6(e), (iii) compactness via 3.6(e); 12.4(c) adds the proof that $\{0,1\}^{[0,1)}$ is not sequentially compact (binary digits), and pointers to 3.6(f) and 14.6 | Outline's question "which proof generalizes to uncountable products" needs a proof that (b) fails there |
| I-5 | Bridge before 12.5: tents on $\mathbb R$ (closed supports, so shrink first; no formula in general; a non-locally-finite sum of tents discontinuous at $0$) | §9 rule 2 |
| I-5 | 12.5(a) lists the facts about locally finite families that (b)–(d) use, plus closed subspaces of paracompact spaces; 12.5(b) choice-free proof (all admissible $U$), with non-paracompact examples (Sorgenfrey plane, deleted plank); 12.5(c) proved for indexed covers with the same index set, plus finite shrinking in normal spaces (for 13.4); 12.5(d) adds the converse and comparisons (CT 12I, 13.4); 12.5(e) proved for every Hausdorff space with an exhaustion $K_m\subseteq\operatorname{int}K_{m+1}$, which covers $\mathbb R^n$ and (with 13.5) σ-compact LCH spaces | Guided-proof granularity; the reader has forgotten Munkres §41; cross-connections |
| I-5 | Bridge before 12.6 (Extension, not required): Rudin's construction computed for the cover $(-\infty,1)$, $(0,\infty)$ of $\mathbb R$ (six sets, stages 1–4) | The construction is opaque without an example; shows where the well-ordering enters |
| I-5 | 12.6 split into (a) $\overline{V_{\alpha,n}}\subseteq U_\alpha$, (b) cover, (c) discreteness, (d) local finiteness, (e) explicit partition of unity from distance functions (compared with 12.5(d)), (f) consequences: third proof that metric spaces are normal; no choice for $\mathbb N$-indexed covers; paracompact ≠ metrizable | Outline asks only for Rudin's proof with choice flagged; (e)–(f) add cross-connections (standing preference) |
| I-5 | Exit 12 [Metrization beyond Urysohn, and manifolds] ★★, anchor `exit-12`, multi-part (Part I/Ch. 11 shape): (a) Nagata–Smirnov (cited), its easy half proved from 12.6; (b) **Smirnov metrization theorem added as a Theorem (cited)** (Munkres §42, Theorem 42.1), with tests; (c) topological manifolds defined, shown regular, metrizable by 12.2, paracompact; (d) summary | The outline's Exit asks to *state* both theorems; style guide check 5 requires a stated unproved result to be a Theorem (cited) in the table, and the outline's table (§6) lists only Nagata–Smirnov. **Deviation from outline §6:** the Cited theorems table needs a row "Smirnov metrization (mentioned only, not used) | Exit 12 | Munkres, *Topology*, §42" (§12 question; §13 instruction) |
| I-5 | Links to Parts I–II and Ch. 11 are live (resolve in the union with the part file and the Ch. 11 file); references to Chapters 13–16, Volume II and the analysis series are plain text | As I-1, I-2, I-4 |
| I-5 | No problem inserted or renumbered; labels and stars as in the outline | — |
| I-6 | Ch. 13 Definitions: compact neighborhood, base of compact neighborhoods, $C_c(X)$, σ-compact, exhaustion, hemicompact, $\operatorname{dist}$ (with $\operatorname{dist}(x,\varnothing)=+\infty$). Worked example after the Definitions (compact neighborhoods in $\mathbb R^d$, $[0,\omega_1)$, $\mathbb Q$) | Outline gives no Definitions list for Ch. 13; every term is defined before use |
| I-6 | Bridges before 13.2 (the point at infinity of $\mathbb R$ and $\mathbb N$), 13.4 (two functions on $[0,3]$, product versus normalization) and 13.6 (Baire on $\mathbb R$ by nested intervals); Worked example before 13.5 (exhaustions of $(0,1)$, the disk, the punctured plane, $\mathbb R^d$) | No ★★★ problem in Ch. 13, so none was required; added as concrete test cases (§9 rule 2, standing preference) |
| I-6 | 13.1: (a) adds "open sets with compact closure form a basis"; (b) adds closed subsets (no Hausdorff needed), open ∩ closed, and the converse (an LCH subspace of a Hausdorff space is open in its closure); (c) proved choice-free (all admissible $W$), with an explicit $\mathbb R^d$ version and a pointer to 16.2(a); new (d): examples ($\mathbb R^{\mathbb N}$, $\ell^\infty$ not LC; manifolds, finite products LC) | Stronger than E7's "open subsets"; cross-connections; choice flagging |
| I-6 | 13.2: (a) proves "$X^*$ Hausdorff ⇔ $X$ LCH" and "LCH = open subspaces of compact Hausdorff spaces"; (b) uniqueness for any compact Hausdorff $Y$ minus a point; (c) a second proof via 3.8(b) and a new proof of 3.8(b); (d) adds convergent sequences, $[0,\omega_1)^*\cong[0,\omega_1]$, and a comparison with $\beta\mathbb N$; (e) adds $\mathbb Q^*$ (compact, not Hausdorff, no base of compact neighborhoods); (f) proper ⇔ continuous extension (for Hausdorff $Y$), functoriality, proper maps to LCH spaces are closed, polynomials | The outline's "(f) proper maps extend" made precise (the converse holds, and needs $Y$ Hausdorff); running examples; multiple expositions |
| I-6 | 13.3: the outline's two routes become (a) and (b); (b) also reproves 13.1(c); new (c) comparison plus an explicit, choice-free formula for metric LCH spaces; new (d) LCH ⇒ completely regular two ways (delivers 11.7(a)); new (e) the deleted plank $T^*$ is LCH and not normal | Outline says "either 11.4 applied to $\overline V$ or 13.2"; both given (author: multiple expositions). (e) answers the outline's Exit question with an example |
| I-6 | 13.4: statement strengthened ($0\le\sum h_i\le1$ on $X$; supports compact); (a) via the finite shrinking of 12.5(c) (delivers 12.5(c)'s promise) and a second route; (c) Rudin's product formula; (d) normalization by $\max(1,g)$; (e) the splitting $f=\sum fh_i$ and a comparison with 12.5(d) | Stronger than E5; delivers a forward reference; two constructions compared |
| I-6 | 13.5: (a) split into construction (DC flagged), hemicompactness, and the converse with paracompactness (delivers 12.5(e)); (b) split into steps (i)–(v), the last property proved twice, plus $\operatorname{dist}(K_n,\mathbb R^d\setminus\Omega)\ge1/n$ and choice-freeness; (c) proved by the isometry $\mathbb C\cong\mathbb R^2$, with the slit plane; new (d): $\mathbb Q$ σ-compact not hemicompact, $[0,\omega_1)$ LCH not σ-compact, uncountable discrete spaces | E8 required exactly as in the outline (both forms, the four properties in bold); (d) shows each hypothesis is needed |
| I-6 | **13.6(d) corrected**: "a countable LCH space without isolated points does not exist" → "a *nonempty* countable LCH space has an isolated point" | The outline's statement is false for the empty space (countable, LCH, no isolated points) |
| I-6 | 13.6: (a) Baire for LCH spaces (DC; none for second countable spaces), compared with the complete-metric version of Analysis Book I; (b) closed-set form (with "contained in"); (c) $\mathbb Q$ not $G_\delta$, plus continuity sets and Thomae's function; (e) the Sorgenfrey antidiagonal (rational versus irrational points), delivering the optional promise of 11.3(c) | Outline's consequences kept; (b) is the form (d) and (e) use; cross-connections |
| I-6 | Exit 13 [What local compactness replaces] ★★, anchor `exit-13`, multi-part (shape of Exits 11–12): (a) the outline's question, sharpened ("one of the two closed sets is compact"); (b) Tietze, LCH form; (c) σ-compact LCH spaces are normal, so $T^*$ is not σ-compact; (d) where Chs. 14–15 and the analysis series use the chapter | Outline's Exit question; Part III exit shape (open question, §12) |
| I-6 | Links to Parts I–II and Chs. 11–12 are live (they resolve in the union with the part file and the Ch. 11, 12 files); references to Chapters 14–16, Volume II and the analysis series are plain text. No problem inserted or renumbered; labels and stars as in the outline; no Theorem (cited) | As I-1, I-2, I-4, I-5 |

## 10. Concordance (only if numbers moved after editing)

| Previous | Now | Reason |
|---|---|---|
| — | — | I-3: no problem, exit or anchor was renumbered in the editor pass. The numbering of Parts I–II as drafted by I-1 and I-2 is final and is published in `Topology-I-Exports-v1.md`. |

## 11. Errata log

| Erratum | Found by | Fixed in | Statement changed? |
|---|---|---|---|
| 10.5(c) (NF 7.5): "no topology … whose convergent sequences are exactly the almost-everywhere convergent ones" does not say that the *limits* agree. The guided proof applies 10.5(a) to the limit $0$, so it needs a topology in which $f_n\to f$ exactly when $f_n\to f$ a.e. Reworded to say exactly that. | I-3 | Part1-2-v1, 10.5(c) | Yes (made precise; the intended theorem and its proof are unchanged). Solutions agent: state the hypothesis on limits explicitly. |
| Outline §5 (Part II integration rule) example "0.2(d) → 3.4(d)" is wrong; NF 0.2(d) is 3.4(b) (3.4(d) is the extreme value theorem) | I-2, confirmed I-3 | Outline only (book text already correct, 9.9(b)); recorded in the exports map | No (book text) |
| **S1-1** (2.1(d)): the reader is asked to prove that the product topology is the initial topology for the projections, which is the Chapter 2 definition. **Accepted** (editorial; mathematics correct). Parenthesis added after the bold export sentence, asking for the real check (agreement with the $U\times V$ topology of 1.6(d)), done directly from cylinders so as not to lean on 2.2(a), which comes later. | Solutions S1 | Part1-2-v1, 2.1(d); solutions S1 2.1(d) and header note updated | No (bold export sentence unchanged; a clarifying parenthesis only). E12 unchanged |
| **S1-2** (3.8(b)): $D^n/S^{n-1}\cong S^n$ is false for $n=0$ ($D^0/\varnothing$ is a point; $S^0$ has two points). **Accepted.** | Solutions S1 | Part1-2-v1, 3.8(b): "For $n\ge1$", and a question why $n=0$ is excluded | Yes (restricted to $n\ge1$). Solutions S1 3.8(b) updated: the remark on $n=0$ now answers the added question |
| **S1-3** (3.9(e)): "explain why each complex in (d) is Hausdorff" has no guided route for $M_g$, $g\ge2$, which (d) *defines* as a complex. **Accepted.** | Solutions S1 | Part1-2-v1, 3.9(e) (guided lemma: attaching cells preserves Hausdorff; induction on skeleta), 3.9(c) (one clause), Ch. 3 Core path | No (the question is unchanged; a guided step is added, and 11.8(b) becomes a second proof). Solutions S1 3.9 notes updated; the proof was already there. Forward reference row updated (§7) |
| **S3-1** (8.8 lead): nonprincipal ultrafilter assumed without a choice tag. **Accepted, with a sharpened tag**: the tag names the existence of $\mathcal U$ as the use, and says that (a)–(d) need no choice once $\mathcal U$ is given, which settles the errata agent's convention question for this problem. 8.7(b), a conditional statement, is left untagged. | Solutions S3 | Part1-2-v1, 8.8 lead; choice log §8 | No (tag only). Solutions S3 8.8 remark updated |
| **S4-1** (Background before 10.5; 10.5(c)): the route needs "$[0,1]$ is not null", which the book neither proves nor cites. **Accepted.** | Solutions S4 | Part1-2-v1, Background before 10.5 (guided proof via 3.5(c)); 10.5(c) (one guiding sentence) | No (statements of 10.5(a)–(c) unchanged). Solutions S4 10.5 header note updated; the lemma was already proved there along the same route |
| **S4-2** (9.9(d), 9.11(b), 10.3(b)): inherited uses of choice not tagged. **Accepted.** Checked: 9.9(d) needs compactness of $\beta D$ (9.7, Zorn through 8.5); 9.11(b) surjectivity needs boundedness of continuous $h$ on compact $\beta\mathbb N$; 10.3(b) uses 10.2's direction "sequences ⇒ nets", which goes through 10.2(b) (countable). 9.9(a)–(c) stay choice-free. The optional remark in 10.2(c) (choice avoidable for $\mathbb R$) was not added to the book; the S4 solution of 10.2(c) already makes it. | Solutions S4 | Part1-2-v1, 9.9(d), 9.11(b), 10.3(b); "Why nets and filters" choice list; choice log §8 | No (tags only). Solutions S4 already carried the tags |
| S2: no errata reported; the points S2 flagged as "not errata" (4.1(b) tag, 5.4(a), 5.5(b) wording, 6.3(e), 6.6(d)–(e), 5.5's ★★★) were reviewed and need no change. (Later, 2026-12-08: the author lowered 5.5 to ★★ on S2's observation; see §12.) S3's note on 7.3(e) and S4's notes on 10.5(b), 9.5, 9.8 and 10.3(a) likewise need no change. | Solutions S2–S4 | — | — |

## 12. Open questions for the author

| Question | Raised by | Answer |
|---|---|---|
| Exit format: is `**Exit N [title] ★★**` with anchor `exit-N` acceptable, or should exits be unstarred `**Exit.**` paragraphs as in the CT book? | I-1 | I-3: kept as is throughout Parts I–II (outline §3 requires a star on every problem). Author (2026-12-08): keep both exit shapes (decision 4): Part I's multi-part ★★ exits and Part II's one-line ★ exits, with the header `**Exit N [title] ★**` and anchors `exit-N`. Done: no format change; each Part II exit now names a connection (see the one-line exits row below). |
| 2.4(c): keep the Challenge proof that $q\times1_{\mathbb Q}$ is not a quotient map (as drafted), or revert to 'state only' and add a Theorem (cited) row? | I-1 | Author (2026-12-08): keep the Challenge proof that $q\times1_{\mathbb Q}$ is not a quotient map; no Theorem (cited) row (decision 1). Done: text unchanged; I-3D rechecked the proof (as in the I-1 notes: $W$ open and saturated, $(n+\varepsilon_n/2,x)\notin W$ for rational $x$ near $c_n$). |
| First countability is defined in Ch. 3 (3.7) while NF 1.5 (now 4.5) defines 'countable neighborhood base' again. Keep both (NF text intact) or replace 4.5's definition by a pointer? | I-1 | I-2: kept NF's wording, prefixed by "Recall from Chapter 1", with a pointer to 3.7; 4.5(d) recalls 3.7(a). Author to confirm. I-3: agrees; no further change. Author (2026-12-08): confirmed: keep the *Nets and Filters* wording in 4.5 with the pointer to 3.7. Done: already so (4.5 lead recalls the terms, 4.5(d) recalls 3.7(a)); no change. |
| The cofinite-topology sequence fact appears as a forward reference in 1.6(c) to 6.5(c) (NF 3.5(c)); NF 0.2 content appears as 3.4. Editor I-3 should check for duplicated wording. | I-1 | I-2: 6.5(c) now recalls T1 from 1.6(c) and keeps only the sequence fact; 7.7, 7.9 recall 3.4. I-3: checked; no duplicated wording remains beyond deliberate "recall and compare" parts. Author (2026-12-08): no separate decision; the standing preference (§0) applies: keep the richer version and point to it from the other. The present recall-and-compare form (6.5(c) → 1.6(c); 7.7, 7.9 → 3.4) already does this; no change. |
| Should Part headings ('Part I. Spaces and maps') appear in the markdown, given that `#` becomes a chapter in the report class? Left to final assembly. | I-1 | Author (2026-12-08): every part gets a part heading (decision 7). Layout change for final assembly: recorded in §13 for I-19; no heading added to the part file now. |
| Convention: $\varnothing$ is connected (Munkres). Confirm. | I-1 | Author (2026-12-08): yes, the empty set is connected (Munkres) (decision 2). Done: stated explicitly in the Ch. 3 Definitions, with where it matters (components and path components are nonempty; $\pi_0(\varnothing)=\varnothing$; 3.1(b), 3.1(c)); one sentence in 3.1(b) and two questions in 3.2(d). E13 (3.2(c), 3.3(a)) untouched. |
| Part II adds *(Choice: …)* tags at places NF did not list (countable unions in 4.1(b), 4.4(a), 4.7(b); strict upper bounds in 4.6(b), 7.8(b), (f); 6.3(d)). Keep them, or keep NF's shorter list only? | I-2 | Author (2026-12-08): keep Part II's extra choice tags (decision 6). Done: no change. |
| Problems NF stated without lettered parts now have parts (some with added guided steps, e.g. 4.3(b), 7.4(a)–(c), 10.2(a)–(b)). Acceptable under "keep the text intact"? The original sentences are all kept. | I-2 | Author (2026-12-08): accept the added lettered parts (decision 6). Done: no change. |
| One-line exits (no lettered part) differ in shape from I-1's multi-part exits. Uniform format for the editor? | I-2 | I-3: kept both shapes. Outline §5 asks for a *one-line* Exit after each *Nets and Filters* Checkpoint, so Part II's exits are one line and ★; Part I's exits are real multi-part problems and ★★. Same header format and anchors. Author to confirm. Author (2026-12-08): keep both shapes (decision 4). Each Part II exit names at least one connection, back to Part I or forward to Part III, Volume II or the analysis series, in one line and in the book's voice. Done: Exits 4–9 each gained one connection (Exit 4 → Exit 3(b); 5 → Ch. 1 neighborhood bases, 5.1; 6 → 3.6(c); 7 → 9B, Ch. 15; 8 → 3.5(a)–(b); 9 → Ch. 15); Exit 10 already pointed to Ch. 16. |
| Section 10A heading ("Cauchy filters, Riemann sums, and convergence spaces") is new; the outline names only 10B. Keep? | I-2 | Author (2026-12-08): keep the 10A heading (decision 6). Done: no change. |
| "Why nets and filters" is a `##` section placed before Chapter 4's `## Core proof path`. The build places no page break before it (it directly follows the chapter heading). Should it instead be a Part II opening page before Chapter 4? Left to final assembly. | I-2 | Author (2026-12-08): "Why nets and filters" becomes the Part II opening page, and every part gets a part heading (decision 7). Layout change for final assembly: recorded in §13 for I-19; the section was not moved now. |
| The short course of NF omits NF 3.7 (= 6.7, now Core and export E12). I-2 added a sentence asking readers to read 6.7(a). Alternatively drop 6.7 from the omission list. | I-2 | Author (2026-12-08): take 6.7 off the short course's skip list (it is Core and export E12) (decision 8). Done: 6.7 removed from the omission list; I-2's sentence replaced by "Keep 6.7, which *Nets and Filters* omitted from its short course: it is a Core problem, and its part (a) is the net and filter half of export E12, which Part III and the analysis series use." |
| Defined terms are set in *italics* in Part I's Definitions paragraphs and in **bold** in Part II's (the *Nets and Filters* style); Part I also uses bold for terms defined inside a problem (order topology, Sorgenfrey line, adjunction space, finite CW complex). Unify (and in which direction), or keep Part II's bold as part of the *Nets and Filters* voice? | I-3 | Author (2026-12-08): bold at the point of definition throughout both parts (the *Nets and Filters* style); italics for emphasis (decision 3). Done: see §9 (I-3D) for the full list; the convention is recorded in §0 for all later parts. |
| 10.7(b) (NF E.2) asks "Is there a row where the traditional proof is clearly the best?". The style guide bans "clearly" as a proof shortcut; here it is part of a question in the original text, so I-3 kept it. Confirm. | I-3 | Author (2026-12-08): keep "clearly" in 10.7(b): it is the original *Nets and Filters* question (decision 9). Done: no change. |
| Outline §4's running example "Hilbert cube: product convergence (6.6)" has no counterpart in the text of 6.6 (NF 3.6 has no Hilbert cube). Leave the trace to the introduction, or add a sentence to 6.6(b)? I-3 did not change NF text for this. | I-3 | Author (2026-12-08): add a short part to 6.6 on the Hilbert cube, in the guided style (decision 9). Done: 6.6(e), at the end of the problem (no renumbering): coordinatewise convergence of sequences in $[0,1]^{\mathbb N}$; $e^{(k)}\to0$, not uniformly and not in the box topology; a countable neighborhood base, so sequences suffice (4.5); contrast with 4.1, 4.5(e); pointers to 12.1, 12.4. The exports file's NF map row for 3.6 needs updating (§4). |
| Part II Core-labeled problems that are not on the outline's Part II Core proof path (4.1, 5.1, 6.4, 6.5, 7.2, 8.4) are not listed in their chapters' Core proof paths, whereas in Part I every Core problem is listed. I-3 kept the outline's path. Add them, or relabel? | I-3 | Author (2026-12-08): add 4.1, 5.1, 6.4, 6.5, 7.2, 8.4 to their chapters' Core proof paths with live links; do not relabel (decision 5). Done: one bullet each; the "Core proof path for Part II" paragraph names them in an added sentence. |
| Choice tags for *assumed* objects: 8.8's lead now carries a tag for the existence of its nonprincipal ultrafilter (erratum S3-1), worded so that (a)–(d) are marked choice-free. Other places that assume a given ultrafilter without constructing it (8.7(b); 9B's nonprincipal points of $\beta\mathbb N$; the Bridge before 8.6) stay untagged. Is this the convention the author wants (tag where a problem's lead supplies the object through 8.3; no tag for conditional statements)? | Errata session, Parts I–II | **Resolved.** Author (2026-12-08): "We don't need to add Choice tag unless you think it helps." Done: no new tags. The 8.8 lead tag is kept, because it helps: it says that only the existence of $\mathcal U$ uses choice and that (a)–(d) are choice-free given $\mathcal U$, which 10.7's ledger needs. The S3 solution's 8.8 remark already agrees and is unchanged. Convention recorded in §0 and outline §11 item 7. |
| 3.9(e) now proves directly that every finite CW complex is Hausdorff (erratum S1-3). Outline §5 says 11.8(b) "completes 3.9(d)". Confirm that 11.8(b) should be written as a second proof (through normality, and compared with the direct proof), as the text of 3.9(e) now promises. | Errata session, Parts I–II | **Resolved.** Author (2026-12-08): "Multiple expositions of the same thing is very instructive!" Done: outline §5 (3.9(d) and 11.8(b)) rewritten for the Chapter 11 drafter (second proof through normality, by induction on skeleta with a closed attaching relation, ending with a short comparison with 3.9(e)); register row 11.8 (§2) and §7 updated; 3.9(e) now says that 11.8(b) "compares the two"; 3.8(d)'s pointer unchanged. |
| 5.5 (★★★) seems light for three stars: (a) and (b) are immediate from 5.4 and (c) needs one idea. It kept the rating settled in the outline (NF "harder" mark); change it? | Solutions S2 (not an erratum); errata session, Parts I–II | **Resolved.** Author (2026-12-08): "Adjust the rating if it's not complex." Done: 5.5 is ★★ (one real idea, by the style guide's definitions), in the part file, the register (§2) and the outline's NF star table. No Bridge precedes 5.5 and none is needed; it stays an Extension problem, on the skip list and off the short course. No solutions file mentions its rating; the exports file's general rule "★★★ for every NF-★ problem" needs an exception (§13). |
| The ladder table in the Chapter 11 Definitions says, without proof, that regular spaces that are not completely regular exist (pointer: Steen and Seebach, *Counterexamples in Topology*). Nothing uses it. Keep the pointer, add a Theorem (cited) row, or drop the sentence? | I-4 | |
| Exit shape for Part III: Exit 11 follows Part I's multi-part ★★ shape (Part III has no *Nets and Filters* Checkpoints). Use this shape for Chapters 12–16? | I-4 | |
| 11.3 was retitled and extended by part (d), the deleted Tychonoff plank (open subspaces of normal spaces need not be normal), which the ladder table, 11.7(a) and Exit 11(b) use. Acceptable? | I-4 | |
| T1 convention: regular, normal and completely regular include T1 (outline, Munkres); the exports E2 and E4 are stated without T1 ("separates closed sets"). Confirm. | I-4 | |
| Exit 12 states the Smirnov metrization theorem as a **Theorem (cited)** (Munkres §42, Theorem 42.1), because the outline's Exit asks for it to be stated and style guide check 5 forbids unproved statements outside the cited list. Add the row to the outline's Cited theorems table (§6), as recorded in §13, or demote it to a Further-reading mention without a statement? | I-5 | |
| Paracompact is defined without the Hausdorff property (Munkres); the text notes that Bourbaki and Dugundji include it. Confirm. | I-5 | |
| Exit 12 follows the multi-part ★★ shape of Part I and Exit 11 (same open question as I-4's on the Part III exit shape). | I-5 | |
| The section and theorem numbers cited for Munkres (§40 Theorem 40.3, Nagata–Smirnov; §42 Theorem 42.1, Smirnov) are from memory of the second edition; the outline (§6) already asks for them to be checked against the book before publication. | I-5 | |
| Notation $X^*$ for the one-point compactification (Kelley; Munkres uses $Y$; others $\alpha X$, $X_\infty$); $f^*$ for the extension of a proper map. Keep, or switch to $X_\infty$ to avoid a clash with dual spaces $X^*$ in Analysis Book III? | I-6 | |
| E5 is drafted in a stronger form (13.4: also $0\le\sum h_i\le1$ on all of $X$). Record the stronger form in the exports table? | I-6 | |
| Exit 13 follows the multi-part ★★ shape of Exits 11–12 (same open question as I-4's and I-5's). | I-6 | |
| Chapter 13 points to results of the analysis series without proving or citing them (Riesz's lemma in 13.1(d); the open mapping theorem for polynomials in 13.2(f)(iv); completeness of $\ell^\infty$ and the complete-metric Baire theorem in 13.6(a)). Nothing in this book uses them, so no Theorem (cited) row was added, as for Chapter 12's pointer to Banach–Alaoglu. Confirm. | I-6 | |

## 13. Instructions for final assembly (I-19)

Recorded by I-3D from the author's decisions of 2026-12-08. These are layout changes: **do not make them before I-19**; the part files keep their present structure until then.

| Item | What I-19 does | Source |
|---|---|---|
| Part headings | Every part gets a part heading: "Part I. Spaces and maps" (before Chapter 1), "Part II. Nets and filters" (before Chapter 4), "Part III. Separation, metrization, and function spaces" (before Chapter 11). The opening toolkit stays before Part I, outside the parts. In the report class `#` is a chapter, so use a part-level division (for example a raw `\part{…}` before the chapter, or pandoc's part division) and check the table of contents; give each heading an anchor (`part-1`, `part-2`, `part-3`) if anything links to it. | Author decision 7; I-1's open question |
| "Why nets and filters" as the Part II opening page | Move the section "Why nets and filters" (anchor `why-nets-and-filters`, now a `##` section inside Chapter 4, directly after the chapter heading) to the Part II opening page: after the Part II heading and before the heading of Chapter 4, starting on its own page. Keep the anchor and all its content (five senses, three-proofs table, roadmap, prerequisites, how to work, Core proof path for Part II, suggested routes, conventions, dictionary, sources). Chapter 4 then opens with its own `## Core proof path`. Check the links to it from 10.6 and 10.7, and the build's page-break rule (style guide §9, step 6). | Author decision 7; I-2's open question |
| Exports file `Topology-I-Exports-v1.md` | If I-10 has not already done so: (i) NF map row 3.6 → 6.6: "Split into (a)–(d); (e) added: the Hilbert cube (author decision, I-3D)"; (ii) "Unnumbered NF material" and the general-rule paragraph: "Why nets and filters" is the Part II opening page, not the start of Chapter 4; (iii) the short course now keeps 6.7; (iv) optionally, NF map row 7.5 → 10.5: "the Background also asks for the proof that $[0,1]$ is not null (erratum S4-1)", and row 5.8 → 8.8: "the lead carries a choice tag for the existence of $\mathcal U$ (erratum S3-1)". No export statement changed in the errata session, so the exports file was not edited. (v) The general rule in "Changes that apply to every problem" ("★★★ for every NF-★ problem") gets the exception "except 5.5 (NF 2.5), lowered to ★★ by the author's decision of 2026-12-08"; optionally note it in the NF map row 2.5 → 5.5. The second author-decisions session changed no export statement, so it did not edit the exports file. | I-3D changes (§9); errata session (§11); author decisions 2 (§12) |
| Cited theorems table (back matter) | Add a row for the Smirnov metrization theorem: "Smirnov metrization (mentioned only, not used) \| Exit 12(b) \| Munkres, *Topology*, §42, Theorem 42.1", unless the author decides otherwise (§12, I-5 question). The Nagata–Smirnov row should point to Exit 12(a). Check both references against Munkres | I-5 (§9) |
| Introduction and "How to use this book" | State the conventions settled by the author: defined terms in bold at the point of definition; the empty space is connected (Munkres), with components nonempty and $\pi_0(\varnothing)=\varnothing$. Trace the running example "Hilbert cube" through 6.6(e), 12.1, 12.4, 12.2–12.3. Follow the standing preference (§0) in the front and back matter: keep cross-connections. | Author decisions 2, 3, 9; standing preference |
