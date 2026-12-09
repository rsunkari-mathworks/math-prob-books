# *Topology Through Problems I*: editor's report on Part III (v1)

*Session I-10 (editor, Part III: Chapters 11–16), 2026-12-08.*

**Outputs**
- `parts/Topology-Through-Problems-I-Part3-v1.md`: the merged part, 901 lines.
- `Topology-Through-Problems-I-Ledger-v1.md`: the updated ledger.
- `Topology-I-Exports-v1.md`: the exports table, now with E1–E10, E14 and E15 added.
- This report.

**Inputs read in full:** outline v2, style guide v3, the ledger, the requirements file, the six chapter files, the six chapter notes and the exports table. For cross-reference checks I also searched `parts/Topology-Through-Problems-I-Part1-2-v1.md`.

## 1. Summary

I merged the six chapter files in order into one part file and edited them in place. **Nothing was renumbered**: no problem, lettered part, exit or anchor. The part has 37 numbered problems, 1 prerequisite problem and 6 exits. The style guide's §10 checks pass on the merged part and on its union with Parts I–II (§6).

I found and fixed **three errata**, all small:
- a false optimality claim in a Bridge;
- a sign slip in a parenthetical check;
- a guided step that did not work as written.

No problem statement and no export statement changed. All chapter drafts were mathematically sound at the level asked for: every statement is true, and every guided step works once these three fixes are made.

Every export of Part III has a confirmed problem number, and they are published in the exports file. The *Nets and Filters* map and the rows E11–E13 are unchanged.

## 2. What I changed, and why

### 2.1 Cross-references (style guide §10, checks 1 and 6)

- **Plain-text references between Part III chapters are now live links.** The drafters left them as plain text because their targets did not yet exist. There are about forty of them; the ledger (§9, row I-10) lists each one. Where a specific part is meant, the link now names it. Examples:
  - "Problem 13.3 proves it" became [13.3](#problem-13-3)(d).
  - "Problem 12.2 applies this" became [12.2](#problem-12-2)(c).
  - "Problem 13.6" in 11.3(c) became [13.6](#problem-13-6)(e).
  - "Exit 16" in 11.5(c) became [Exit 16](#exit-16)(b).
- **Pointer accuracy.**
  - Exit 14(d) said "Problem 15.4 uses $C(\beta\mathbb N)\cong\ell^\infty$". It now says 15.4(b) *proves* it.
  - Exit 15(d) now names 16.5(e).
  - In 16.5(d)(ii), "by the construction of [10.2](b) and (a)(ii)" read as a reference to a nonexistent part 10.2(a)(ii). It now says "part (a)(ii) of this problem".
- **Every link was checked down to the cited part.** I checked each link and each lettered or roman part it cites, for example "[7.8](d)", "[3.9](e)" and "[14.1](c)(i)", by script and by hand. The text at the target says what the reference claims. Two examples:
  - 11.8(a) and 12.3(b) cite the $[0,1]/(0,1)$ example; it is in 3.9(e).
  - 14.3(c)(iii) cites "the map $q:\mathbb R\to\mathbb R/\mathbb Z$ of 2.4(c)"; that map is the one in 2.4(c), which collapses $\mathbb Z$ to a point.

### 2.2 Voice and uniformity

- **"Two proofs" bullets.** The Core-proof-path bullets of Chapters 11 and 12 said "Other second proofs". They now say "Second proofs elsewhere", the wording of Chapters 14 and 15.
- **Notation clash.** In 11.3(a), the countable dense set $Q$ is renamed $D$. In Part III, $Q$ means the Hilbert cube (6.6(e), Chapter 12, 14.6), and the Sorgenfrey argument sits right next to $\mathbb Q$. The register and notation rows are updated.
- **Chapter 16 opening note.**
  - The nested italics broke the emphasis; this is fixed.
  - The note is moved under `## Core proof path`. In a test build of Parts I–III, the build's page-break rule (style guide §9, step 6) left "Chapter 16. Uniform spaces" alone on a page with only this note.
- **New cross-connection.** Exit 13(a) separates a compact set from a closed set by a function. 16.2(b)(iv) separates them by an entourage. Each now points to the other, in one sentence each, following the author's standing preference for cross-connections.
- **Checked and left alone:**
  - Every Core-labelled problem of every chapter appears in its Core proof path with a live link (ledger §0).
  - Definitions paragraphs set defined terms in bold and recalled terms in italics.
  - Every chapter has a Definitions paragraph and a Worked example, and every ★★★ Core problem has a Bridge.
  - All six exits have the same multi-part ★★ shape.
  - Choice tags are present at every use I checked against the choice log.
  - None of the banned words ("clearly", "simply", "easy to see", "obvious") appear.

### 2.3 Star calibration

I left every rating unchanged. ★★★ marks exactly the multi-step problems:
- 11.3, 11.4, 11.6;
- 12.2, 12.5, 12.6;
- 14.3, 14.5;
- 15.2;
- 16.5 (Challenge).

Every other problem needs one real idea and is ★★. Three borderline cases, compared across chapters:
- 11.1 has four short parts, each one idea: ★★.
- 13.2 has six parts, but each is a check or one idea: ★★.
- 16.1 is long, but it is a sequence of one-line verifications with a third-of-$V$ trick: ★★.

These are consistent with the ratings in Parts I–II: 2.1 and 3.6 are ★★ and ★★★ for the same reasons.

### 2.4 Duplication and definition gaps

- **Duplication.** No duplicated material had to be removed. Every repetition I found is a deliberate second proof, each pointing to the other in the "multiple expositions" spirit the author asked for. Examples:
  - $\mathbb Q$ not locally compact, three times (13.1(b), 13.2(e), 13.6(d)).
  - Metric spaces are normal, three times (11.2(a), 11.5(b), 12.6(f)).
  - The doubled radius in 13.1(c) and 16.2(a).
  - Lemma A in 14.4(a) and 16.4(b)(iii).
- **Definitions.** I found no definition gap. Every term used in Part III is defined in Part III or recalled from an earlier place; the ledger's definitions register (§5) lists each one, and I spot-checked about thirty. Examples:
  - $G_\delta$ is defined in 11.4(f) before 13.6 uses it.
  - "topological manifold" is defined in Exit 12(c) before 13.1(d) uses it.
  - hemicompact is defined in the Chapter 13 Definitions before Chapter 14 uses it.
  - $\ell^\infty$ is defined in 13.1(d) before Chapter 15 uses it.
  - "dense embedding" and "Stone–Čech compactification" are recalled from 9B, not redefined.

## 3. Mathematical check and errata

I checked every problem and every lettered part of Chapters 11–16, including Bridges, Worked examples and exits, at the level of "is the statement true, and do the guided steps work". Where a computation is given I redid it, for example:
- the Rudin construction on $\mathbb R$ before 12.6, stage by stage;
- the $D$-ball nesting in the Worked example of Chapter 12;
- the tent functions before 13.4 and before 12.2;
- the three compactifications of $\mathbb N$;
- the $K_n$ of the four open sets before 13.5;
- the $\rho$, $\rho'$ example of 14.2(c);
- the Sorgenfrey argument of 13.6(e);
- the Bridge before 16.5.

The ledger's errata log (§11) records the three errata as I10-1 to I10-3:

| Erratum | Where | Problem | Fix | Statement changed? |
|---|---|---|---|---|
| I10-1 | Bridge before 11.6, last sentences ("Why thirds?") | It claimed that the error bound $\max(1-c,t+c)$ is smallest, namely $\tfrac23$, at $t=c=\tfrac13$. That is false: $c=\tfrac12$ with small $t>0$ gives $\tfrac12+t$. | Rewritten: the corrections add up to $c/(1-r)$ with $r=\max(1-c,t+c)$, so the bound of $f$ is kept exactly when $t+c\le1-c$. Any $c<\tfrac12$ with $0<t\le1-2c$ works, with ratio $1-c$; $t>0$ keeps $A_\pm$ disjoint. Thirds are the symmetric choice $t=c$: convenient, not forced, and not the fastest. | No (a Bridge remark). 11.6 and export E4 are unaffected |
| I10-2 | 15.3 lead | "The indicator function of $\{d\}$ is an Urysohn function" for $(\{d\},C)$ has its values reversed. | Use the indicator of $D\setminus\{d\}$. | No |
| I10-3 | 15.5(b)(i) | The step "$\widehat A$ and $\widehat B$ are disjoint open sets visited infinitely often, so the sequence does not converge" is invalid. In $\mathbb R$, $(-1)^k/k$ visits both half-lines infinitely often and converges. | Use $\widehat A$ and $\widehat{\mathbb N\setminus A}$, which are disjoint, open and **cover** $\beta\mathbb N$ (9.6(a)); the counterexample is added as a warning. | No (15.5(b) unchanged). The second proof, by extending $\mathbf 1_A$, was already correct |

**For the solutions agents of Chapters 11–16.** No Part III solutions exist yet, so no solution file needed a change. The chapter notes' solutions-needed lists remain valid, with three adjustments:
- Answer the Bridge before 11.6 with the corrected analysis (I10-1).
- Write 15.5(b)(i) with the covering pair $\widehat A$, $\widehat{\mathbb N\setminus A}$ (I10-3).
- 11.3(a) now writes the dense set as $D$.

**Points I checked closely and found correct** (so that the solutions agents need not reopen them):
- the injectivity step of Jones's lemma;
- the disjointness of the two families in the choice-free proof of 11.2(d);
- 12.6(d)(i), whose radii add up to at most $2^{-j}$;
- 13.2(f)(i): the direction "continuous extension ⇒ proper" uses that $Y$ is Hausdorff;
- 13.6(e): an $x\in E_n$ exists in $(\max(a,q-\min(\varepsilon,\tfrac1n)),q)$ because $E_n$ is dense in $(a,b)$;
- the converse of Ascoli for compactly generated spaces, 14.5(d)(iii);
- 14.3(b)(iv): the compact-open topology is the coarsest topology that makes evaluation continuous;
- the closure formula $\overline M=\bigcap_VV\circ M\circ V$ under the book's composition order, 16.1(a)(iii);
- the bound $5\varepsilon/3<2\varepsilon$ behind "enlarge late tails by $\varepsilon/3$" in 16.5(d)(ii);
- the corrected statement of Weil's theorem in Exit 16.

## 4. Forward promises

I re-verified every forward reference in ledger §7 that is made in, or delivered in, Chapters 11–16. Each target exists, carries the promised content in the part named, and says that it keeps the promise where the text claims it does. Examples:
- 11.3(c) → 13.6(e);
- 11.7(a) → 13.3(d);
- 11.5(c) → Exit 16(b);
- 12.3(c) → 15.5(c);
- 12.5(c) → 13.4(a);
- 12.5(e) → 13.5(a)(iii);
- Exit 13(d) → 14.3, 14.5(c), 14.2, 15.1(b);
- Exit 14(d) → 15.4(b), 16.4(b)(ii);
- Exit 15(d) → 16.5(e)(ii).

The promises made in Parts I–II and delivered in Part III all have their targets:
- 2.4(c) → 14.3(c);
- 3.7(c) → 11.2(d), 11.3(c), 12.2(e)(ii);
- 3.8(d) and 3.9(e) → 11.8(b), with the comparison in 11.8(c);
- 6.6(e) → 12.1(b), 12.4;
- Chapter 9 → 15.2, 15.3;
- Chapter 10 and Exit 10 → 16.3.

Those references in Parts I–II are still plain text, because they lie in the Parts I–II file, which this session does not output. Turning them into live links is a short step at final assembly; ledger §13 lists each one.

The remaining promises point outside this book: to Volume II and to the analysis series. None of them is used as an input anywhere in Part III.

## 5. Exports confirmed

The exports file now has a new section 3, in the format of the requirements file (§5), with a quick-reference line. **These numbers are stable from now on.**

| Export | Problem number(s) |
|---|---|
| E1 | 11.2(a), 11.2(b) |
| E2 | 11.4 |
| **E3** (imported by Analysis Book I) | 13.1(c) (lemma), 13.3 |
| **E4** (imported by Analysis Book I) | 11.6(b) (bounded), 11.6(c) (unbounded) |
| E5 | 13.4 |
| E6 | 12.2 (with 12.2(d)), 12.3(a) |
| E7 | 13.2(a) (uniqueness 13.2(b)), 13.1(b) |
| **E8** (imported by Analysis Book I) | 13.5(a); 13.5(b) for $\mathbb R^d$ (Analysis Book I, Problem 2.5); 13.5(c) for $\mathbb C$ |
| E9 | 14.1(a), 14.2(b) (bold (iv) for $\Omega\subseteq\mathbb C$) |
| **E10** (imported by Analysis Book I) | 14.4(a) (Lemma A), 14.4(b) (Lemma B), 14.5 (with 14.5(d), (e)) |
| E14 | 15.2, 15.4(a), 15.4(b) |
| E15 | 16.1, 16.2(a), 16.2(b) (the entourage lemma), 16.2(c), 16.2(d), 16.3, 16.4(b), 16.5 |

E11, the fifth export Book I imports, is 9.3, published earlier and unchanged.

Every statement is proved exactly as required or in a stronger form:
- E2 and E4 do not use T1.
- E5 adds $\sum h_i\le1$ on all of $X$.
- E9 holds for any hemicompact $X$ and any metric $Y$.
- E10 also gives the closure equal to the pointwise closure, and the converse under weaker hypotheses.
- E14 adds the isometric, order-preserving isomorphism and the adjunction.
- E15's lemma uses neither the Hausdorff property nor choice.

## 6. Style guide §10 checks on the merged part

1. **Anchors and links.**
   - The part file alone: 50 anchors, no duplicates. Its only unresolved links point into Parts I–II, as expected.
   - The union with the Parts I–II file: 155 anchors, no duplicates, **no broken links** (`shared/check.py`).
   - Every cited lettered or roman part exists at its target (separate script, then by hand for the Two proofs headers "(a) Traditional." etc.).
2. **Numbering.** 11.1–11.8, 12.1–12.6, 13.1–13.6, 14.1–14.6, 15.1–15.5 and 16.1–16.6 are consecutive, and each anchor matches its header. Exits 11–16 and `prep-uniform-limits` are present.
3. **Stars.** Every problem, the prerequisite problem and every exit has a star rating.
4. **Solutions coverage.** Every ★★/★★★ problem, every Two proofs problem (11.5, 12.4, 14.6, 15.3), the prerequisite problem and every exit are on the chapter notes' solutions-needed lists; §3 above gives the adjustments. No solutions file for Part III exists yet.
5. **Theorem (cited).** There are three:
   - Nagata–Smirnov (Exit 12(a)), which is in the outline's table.
   - Smirnov (Exit 12(b)), which needs a row in the cited-theorems table (ledger §13).
   - Weil (Exit 16), whose table row needs its wording fixed (ledger §13).

   I found no stray "as an input" phrasing. The pointers to the analysis series are marked as statements that nothing in the book uses.
6. **Renumbering.** None, so no stale numbers. The concordance (ledger §10, exports file §4) records "no change".
7. **Rendering.** I built a test PDF of Parts I–III with pandoc and XeLaTeX (style guide pipeline, `book` mode) and looked at sample pages. Headers, lists, mathematics and stars render correctly. The Chapter 16 layout issue found there is fixed (§2.2). A full visual check of all pages is left to final assembly.

Mathematical delimiters are balanced on every line.

## 7. Remaining concerns and open questions

All of these are also in ledger §12 or §13.

1. **Plain-text references from Parts I–II into Part III.** They should become live links at assembly; ledger §13 lists them. I did not edit the Parts I–II file.
2. **Notes deferred in the exports file.** The I-3D notes to the *Nets and Filters* map (6.6(e), the Part II opening page, 6.7 in the short course, the 5.5 star exception) were not added. My instructions say to keep the map unchanged, so they are left to I-19 as notes only, with no change to any number. The E11 row still says "within Volume I: 12.4, 14.5, 15.2 (planned)"; all three are now delivered.
3. **Which analysis book consumes E1.** The requirements file's outline lists E1 under Analysis Book I, Chapter 2. Outline §8 says Book I imports only E3, E4, E8, E10 and E11. The exports table lists E1 for III.16 and E2–E4, with a note. Worth confirming with the analysis agent.
4. **Open author questions from the drafters.** These are still open; ledger §12 gives my recommendation for each:
   - the exit shape: keep the multi-part ★★ shape;
   - the additions beyond the outline: keep them;
   - the pointers to the analysis series: keep them as pointers;
   - the notation: keep it;
   - Smirnov as a Theorem (cited): yes.
5. **The ladder table's pointer to Steen and Seebach** (regular spaces that are not completely regular exist) is an unproved remark that nothing uses. I left it as a pointer, pending the author's answer to I-4's question.
6. **Section and theorem numbers in Munkres and Kelley** (40.3, 42.1, 46.8, 47.1, Exercise 27.2; Kelley, Chapter 6) are from the drafters' memory. They should be checked against the books before publication (outline §6).
7. **Ledger formatting.** I fixed two pre-existing malformed table rows: the E11 row of §3 was missing a cell separator, and the 11.6 row of §2 had a bare `|` inside math. No content changed.
