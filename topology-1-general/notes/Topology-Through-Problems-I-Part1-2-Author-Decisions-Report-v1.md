# *Topology Through Problems I*: the author's decisions on Parts I–II applied (v1)

*Session I-3D, 2026-12-08. The companion to* `parts/Topology-Through-Problems-I-Part1-2-v1.md` *(updated in place). It records what changed and where, the checks run, and what the solutions agents need to know. The ledger has the full change log (§9), the author's answers (§12), the standing instructions (§0) and the instructions for final assembly (§13). The outline's section 11 now records the standing preference and these decisions (items 5 and 6); nothing else in the outline changed.*

## 1. Summary

- **Standing preference recorded** (ledger §0, outline §11 item 5): "I want a thorough, clear, precise book that highlights cross-connections. Do not cut material that illustrates an application of a concept, a different viewpoint, or a cross-connection." This session followed it. Nothing was cut; every change adds a statement, a pointer or a connection.
- **No renumbering.** No problem, part, exit or anchor moved. The one new lettered part, **6.6(e)**, sits at the end of its problem.
- **No export statement touched.** E11 (9.3), E12 (2.1(b), 2.1(d), 6.7(a)) and E13 (3.3(a), 3.2(c)) are word for word as published. The only edits near an export are these:
  - 3.3's lead paragraph, where the terms segment, polygonal path and polygonally path-connected are now bold;
  - the Chapter 2 Definitions, where the terms are now bold.

  Neither changes a statement. Nothing had to be stopped and recorded.
- Part file: 1,176 lines (was 1,169), 105 anchors, 492 internal links (was 452), all resolving.

## 2. Changes, by decision

| Decision | Where | What was done |
|---|---|---|
| 1. 2.4(c) Challenge proof | 2.4(c) | No change. I rechecked the proof (the set $W$ is open and saturated; for a rational $x$ close to $c_n$, the point $(n+\varepsilon_n/2,x)$ lies outside $W$). No cited theorem was added. |
| 2. $\varnothing$ is connected | Ch. 3 Definitions; 3.1(b); 3.2(d) | The Definitions now say: the singletons are connected, and so is the empty space, since it is not the union of two disjoint *nonempty* open sets (Munkres; some authors require nonempty). The empty space is path-connected, vacuously. A short passage says where the convention matters and why it is harmless: components and path components are equivalence classes of points, so each is nonempty; $\varnothing$ is connected but has no components, and $\pi_0(\varnothing)=\varnothing$; the convention makes 3.1(c) exact ($\varnothing$ is an interval) and lets 3.1(b) include an empty factor. 3.1(b) gains one closing sentence (an empty factor gives the empty product, which is connected). 3.2(d) gains two questions: what are $\pi_0(\varnothing)$ and $\pi_0(\{p\})$, and why is a nonempty space path-connected exactly when $\pi_0(X)$ has one element? |
| 3. Bold defined terms | Throughout | The Definitions paragraphs of the toolkit and Chapters 1–3 were converted from italic to bold. Two pointers in the Chapter 1 Definitions stay in italics, "Sorgenfrey line" and "order topology", because those terms are defined (in bold) in 1.1(c) and 1.5. Also bold now: the choice forms in the toolkit's Starting point; T3(a) **immediate successor**; 1.4(d) **equivalent** metrics; 1.5 **open rays**; 3.3 **segment**, **polygonal path**, **polygonally path-connected**; 3.9(a) **attaching an $n$-cell**; 3.9(c) **characteristic map**, **open cell**; Exit 1(c) **topological**; Exit 3(c) **cocountable topology**. In Part II, these italic definitions became bold: **refines**, **finer than**, **strict refinement** (Why nets and filters); **preorder** (Ch. 4); **principal filter**, **Fréchet filter** (Ch. 5); **generates** (5.1(a)); **two-valued measure** (8.7); **dense embedding** (9B); **tagged partition**, **Riemann sum**, **mesh** (10.3); **open** (10.4); **null**, **almost everywhere** (Background before 10.5); **$\varepsilon$-small** (Exit 10). Italics stay for emphasis, for recalled terms (4.5, 7.8, 10A, the Conventions bullet), for alternative names ("subbase", "proper" filters), for the lemma name "separation lemma" (3.4(a)), and for "initial topology" in 2.1(a), which the Chapter 2 Definitions define. |
| 4. Exits | Exits 4–9 | Both shapes are kept. Each Part II exit is still one sentence, and now names a connection. **Exit 4:** like the sequence argument of Exit 3(b), which tested its sequence only against the balls $B(x,1/n)$. **Exit 5:** a neighborhood base at $p$ in the sense of Chapter 1 is exactly a filter base generating $\mathcal N(p)$ (5.1). **Exit 6:** compare the subsequences of odd and of even terms, and the subsequence arguments of 3.6(c). **Exit 7:** Section 9B and Chapter 15 make the nonprincipal ultrafilters on $\mathbb N$ the new points of $\beta\mathbb N$. **Exit 8:** "without the tube lemma of 3.5(a)–(b), and compare the two proofs". **Exit 9:** the third role of filters returns in Chapter 15 (Stone–Čech for Tychonoff spaces, compared with $\beta D$). Exit 10 already pointed forward to Chapter 16 and is unchanged. Part I's exits are unchanged. |
| 5. Core proof paths | Chs. 4–8 Core paths; Why nets and filters | One bullet each, with live links and no relabelling. **4.1:** the cube example; it returns in 4.4, 4.5(e) and 9.8, and Chapter 12 uses it for non-metrizability. **5.1:** filter bases, and the filters of this part given by bases (6.4, 7.1(c), 7.4, 7.5(b)). **6.4:** closure by filters, the filter form of 4.2, from 1.2(a); the same construction appears in 7.1(c) and 7.5(b). **6.5:** Hausdorff iff unique limits; used in this form in 7.9 and 9.9(e). **7.2:** a convergent subnet from the triples, without choice; used in 7.4(c), and generalized by 7.3. **8.4:** (e) is the ultrafilter form of 6.1(d), and (d) is the step behind 8.5(b). The paragraph "Core proof path for Part II" keeps the outline's list and adds one sentence naming the six problems. |
| 6. Choice tags, lettered parts, 10A | — | No change. |
| 7. Part headings; "Why nets and filters" as the Part II opening page | Ledger §13 | Not done now, as instructed. The ledger's §13 tells I-19 what to do: part headings (with the toolkit before Part I), moving the section with its anchor and content, the links from 10.6 and 10.7, and the page-break rule. |
| 8. Short course | Why nets and filters, Suggested routes | 6.7 is removed from the omission list. I-2's sentence is replaced by: "Keep 6.7, which *Nets and Filters* omitted from its short course: it is a Core problem, and its part (a) is the net and filter half of export E12, which Part III and the analysis series use." |
| 9. Hilbert cube; "clearly" | 6.6(e); Ch. 6 Core path; 10.7(b) | **New 6.6(e)** *(The Hilbert cube.)*: $Q=[0,1]^{\mathbb N}$; using (a)–(b), sequences converge exactly when they converge coordinatewise; $e^{(k)}\to0$ in $Q$, although $\sup_n|e^{(k)}_n|=1$ and no $e^{(k)}$ lies in the box-open $\prod_n[0,\tfrac12)$, so product convergence is neither uniform convergence of the coordinates nor box convergence (compare (d)); the sets $\{y:|y_n-x_n|<1/N\text{ for all }n\le N\}$ form a countable neighborhood base at $x$, so sequences suffice in $Q$ (4.5); contrast with 4.1 and 4.5(e); plain-text pointers to 12.1 (metrizable) and 12.4 (compact two ways). The Ch. 6 Core path bullet for 6.6 gains one sentence pointing to (e) and Chapter 12. "Clearly" is kept in 10.7(b). |
| First countability (I-1's question) | 4.5 | Confirmed and unchanged: the *Nets and Filters* wording is kept ("Recall from Chapter 1 …", with the pointer to 3.7), and 4.5(d) recalls 3.7(a). |

## 3. Mathematics of the additions (checked)

- **6.6(e).** Coordinatewise convergence is (a)–(b) for sequences, since a sequence is a net. Each $e^{(k)}$ has coordinate $0$ at every $n\ne k$, so $e^{(k)}_n\to0$ for each fixed $n$. Also $\sup_n|e^{(k)}_n|=e^{(k)}_k=1$. And $e^{(k)}\notin\prod_n[0,\tfrac12)$, because its $k$th coordinate is $1$; the set is box-open because $[0,\tfrac12)$ is open in $[0,1]$. For the neighborhood base, let $V_N=\{y:|y_n-x_n|<1/N,\ n\le N\}$. Each $V_N$ is a finite intersection of cylinders, so it is open, and it contains $x$. Given a basic neighborhood $\prod U_n$ of $x$ with $U_n\ne[0,1]$ only for $n$ in a finite set $F$, choose for each $n\in F$ an $\varepsilon_n$ with $(x_n-\varepsilon_n,x_n+\varepsilon_n)\cap[0,1]\subseteq U_n$. Then take $N\ge\max F$ with $1/N\le\min_{n\in F}\varepsilon_n$; this gives $V_N\subseteq\prod U_n$. Only finitely many radii are chosen, so this step uses no choice. "Sequences suffice" is then 4.5(b)–(c), which carry their own countable-choice tags.
- **Chapter 3 convention.** $\varnothing$ is vacuously connected and path-connected. Every equivalence class is nonempty. $\varnothing$ is an interval by the definition, so 3.1(c) needs the convention to read "intervals = connected subsets". 3.1(a)'s $\{0,1\}$-criterion holds vacuously for $\varnothing$. The answers to the new questions in 3.2(d): $\pi_0(\varnothing)=\varnothing$ and $\pi_0(\{p\})=\{\{p\}\}$; a nonempty $X$ is path-connected exactly when it has exactly one path component.
- **Exit 5 addition.** A neighborhood base $\mathcal V$ at $p$ is nonempty ($X$ contains a member), its members are nonempty (they contain $p$), and $V_1\cap V_2$ is a neighborhood, so it contains a member. Its supersets are exactly the neighborhoods. Conversely, a filter base that generates $\mathcal N(p)$ consists of neighborhoods, and every neighborhood contains one of its members. So "neighborhood base at $p$" and "filter base generating $\mathcal N(p)$" coincide.
- **Exit 6 addition.** The odd and even subsequences are constant ($0$ and $1$), and their tail filters are the principal filters of $\{0\}$ and $\{1\}$. Both refine the tail filter (the supersets of $\{0,1\}$).
- **Core-path claims.** Each claim was checked against its target: 4.1 → 4.4, 4.5(e), 9.8(c); 5.1 → 6.4(a), 7.1(c), 7.4 (lead), 7.5(b); 6.4 → 4.2, 1.2(a), 7.1(c), 7.5(b); 6.5 → 7.9(e), 9.9(e); 7.2 → 7.4(c), 7.3(d); 8.4(d) → 8.5(b); 8.4(e) → 6.1(d).

## 4. For the solutions agents

- **6.6 (★★, already on the solutions list): write an entry for the new part (e).** Intended route:
  - Apply (a)–(b) to sequences.
  - Show that $e^{(k)}\to0$ coordinatewise, while the sup distance is $1$ and the box-open set $\prod_n[0,\tfrac12)$ contains no $e^{(k)}$.
  - Show that the sets $V_N$ form a neighborhood base, as in §3.

  Traps:
  - The sets $V_N$ restrict the first $N$ coordinates *and* shrink the radius. Using a fixed radius, or only the first $N$ coordinates, gives no base.
  - Part (e) itself uses no choice; the remark that sequences suffice goes through 4.5(b)–(c), which use countable choice.
  - Do not prove metrizability or compactness here; they belong to 12.1 and 12.4.
  - Part (d)'s natural example on $\{0,1\}^{\mathbb N}$ is the same sequence $e^{(k)}$ (the I-2 notes use $\mathbf 1_{\{n\}}$). Part (e) says "compare (d)", so the solutions should point back to (d).
- **3.1 (★, routine) and 3.2 (★★).** In 3.1(b), add one line for an empty factor. In 3.2(d), answer the new questions: $\pi_0(\varnothing)=\varnothing$; $\pi_0(\{p\})$ is a single point; a nonempty space is path-connected exactly when $|\pi_0(X)|=1$. In 3.3(a) (E13), the case $\Omega=\varnothing$ is vacuous ("fix $a\in\Omega$" needs $\Omega\ne\varnothing$); note this in the solution.
- **Exits 4–9 (★, one line).** They are not on the coverage list. If the solutions file has entries for them (adapted from the *Nets and Filters* companion), add these points:
  - Exit 5: the neighborhood-base/filter-base equivalence of §3.
  - Exit 6: the odd and even subsequences.
  - Exit 8: a short comparison with the tube-lemma proof of 3.5(b). The ultrafilter proof uses 8.5 (Zorn, through 8.3) and 6.6; the tube-lemma proof uses neither and needs no choice.
- **Short course.** The completed dictionary and the hints are unaffected. Any solutions-file remark about the short course should keep 6.7.
- **Bold terms.** No statement changed, so no solution is affected.

## 5. Checks (style guide §10)

1. **Anchors and links.** `shared/check.py`: 105 anchors, no duplicates, no broken links. All 492 links resolve. For every link text of the form `C.N` or `Exit N`, the target matches.
2. **Numbering.** Chapters 1–10 have 6, 5, 9, 7, 5, 7, 10, 8, 11 and 8 problems, consecutive. Each `problem-C-N` anchor matches its header.
3. **Stars.** All 89 problem, toolkit and exit headers carry stars.
4. **Solutions coverage.** 6.6 (★★) gains part (e); this is listed above for the solutions agent. No other ★★ or ★★★ problem gained content, except the two questions added to 3.2(d). No problem was added or removed.
5. **No unproved inputs.** No new Theorem (cited) or "as an input" phrasing. The new pointers to Part III (12.1, 12.4, Chapters 12 and 15) are plain text, as before, and are logged as forward references in ledger §7. "Simply", "clearly" and "it is easy to see" do not appear, apart from the kept "clearly" in 10.7(b).
6. **Renumbering.** None.
7. **Rendering.** I built a test PDF of the part with pandoc and XeLaTeX (report class, anchors converted to spans). The Chapter 3 opening page (the new connectedness convention, bold terms) and the 6.6 page (the new part (e)) render correctly.

## 6. For later sessions

- **I-10, or I-19 if I-10 has not done it:** update `Topology-I-Exports-v1.md`.
  - In the NF map row 3.6 → 6.6, add "(e) added: the Hilbert cube".
  - The NF Introduction becomes the Part II opening page at assembly.
  - The short course keeps 6.7.

  This session was not given the exports file as an output, so these are recorded in the ledger (§4 and §13) instead.
- **I-19:** part headings, and "Why nets and filters" as the Part II opening page (ledger §13). The introduction should state the bold-terms and empty-set conventions, and trace the Hilbert cube through 6.6(e), 12.1, 12.4 and 12.2–12.3.
- **Every later drafting session (Part III):** follow ledger §0. That means bold defined terms, Core proof paths that list every Core problem, exits that name a connection, and the standing preference on cross-connections.
