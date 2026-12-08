# *Topology Through Problems, Volume I*: errata report for Parts I–II (v1)

*Errata session for Parts I–II (toolkit and Chapters 1–10), 2026-12-08. Inputs: the errata files of solutions batches S1–S4 (`solutions/Topology-Through-Problems-I-Errata-S1-v1.md` … `-S4-v1.md`). Each erratum was checked independently against `parts/Topology-Through-Problems-I-Part1-2-v1.md` before it was applied. The part file was corrected in place. No problem, part or anchor was renumbered. No export statement changed, so `Topology-I-Exports-v1.md` was not edited. The ledger's errata log (§11) records every item.*

## Summary

| ID | Location | Verdict | Statement changed? | Solutions file changed |
|---|---|---|---|---|
| S1-1 | 2.1(d) | Accepted (editorial) | No: a parenthesis after the unchanged bold export sentence | S1 (header note; 2.1(d) check written out) |
| S1-2 | 3.8(b) | Accepted | Yes: restricted to $n\ge1$ | S1 (header note; 3.8 note; $n=0$ remark now answers the added question) |
| S1-3 | 3.9(e) | Accepted | No: a guided step is added; the question is unchanged | S1 (header note; 3.9 notes; "second proof" wording) |
| S3-1 | 8.8 lead | Accepted, sharpened wording | No: a choice tag only | S3 (8.8 remark) |
| S4-1 | Background before 10.5; 10.5(c) | Accepted | No: the Background gains a guided step, and (c) gains one guiding sentence | S4 (header note; 10.5 note) |
| S4-2 | 9.9(d), 9.11(b), 10.3(b) | Accepted | No: choice tags only | S4 (header note only; the entries already carried the tags) |

S2 reported no errata. Its "points checked" list, S3's note on 7.3(e), and S4's "checked and not errata" list were reviewed and need no change to the book.

## Details

### S1-1 (2.1(d)): accepted

**Check.** The Chapter 2 Definitions define the product topology as the initial topology for the projections, so the second half of the bold sentence in 2.1(d) asks the reader to prove a definition. The mathematics is correct. The real content is that this topology agrees with the topology on $X\times X$ that 1.6(d) used ahead of Chapter 2, with basis the sets $U\times V$.

**Fix.** The bold sentence is export wording (E12 (iii)), so it is untouched. After it, a parenthesis says that for products this is the definition, and asks for the real check: the finite intersections of the cylinders $\pi_1^{-1}(U)$ and $\pi_2^{-1}(V)$ are exactly the sets $U\times V$. I phrased the check directly in terms of cylinders, with "as 2.2(a) shows for products in general" as a comparison. The errata agent's wording ("using 2.2(a)") would make 2.1(d) lean on a later problem. **Solutions:** the S1 entry for 2.1(d) now writes out the cylinder computation, including the empty intersection.

### S1-2 (3.8(b)): accepted

**Check.** For $n=0$, $D^0$ is a point and $S^{-1}=\varnothing$. Under the Chapter 2 definition of $X/A$ (the classes are $A$ and the singletons outside $A$), collapsing $\varnothing$ identifies nothing, so $D^0/\varnothing$ is a point, while $S^0$ has two points. The statement is false for $n=0$. (The suggested map is also meaningless there.) 3.9(d) already restricts to $n\ge1$.

**Fix.** "For $n\ge1$, show that $D^n/S^{n-1}\cong S^n$", plus one question: "Why must $n=0$ be excluded? ($D^0$ is a point and $S^{-1}=\varnothing$; compare the definition of $X/A$ in Chapter 2.)" I did not adopt the alternative convention $X/\varnothing=X\sqcup\{*\}$, which would contradict the definition. **Solutions:** the S1 entry was already for $n\ge1$; its remark on $n=0$ now answers the new question.

### S1-3 (3.9(e)): accepted

**Check.** (d) *defines* $M_g$ as a cell complex. For $S^n$, the torus and $\mathbb{RP}^n$, (d) identifies each complex with a space that 3.8 shows is Hausdorff. For $g\ge2$, nothing in Chapter 3 identifies $M_g$ with a known Hausdorff space, and normality (11.8(b)) is not yet available. So the request "explain why each complex in (d) is nevertheless Hausdorff" had no guided route for $M_g$. I checked the proposed lemma, that attaching finitely many $n$-cells to a Hausdorff space gives a Hausdorff space. By 2.3(b) it suffices to separate points by disjoint saturated open subsets of $X\sqcup\bigsqcup_jD^n$:

- for two points in open cells, use small balls;
- for a cell point and a point of $X$, use a ball and the complement of its closure;
- for two points of $X$, use $O\sqcup N(O)$ with $N(O)=\{z:|z|>\tfrac12,\ z/|z|\in\varphi^{-1}(O)\}$. This set is open and saturated, because it meets the attaching spheres exactly in $\varphi^{-1}(O)$, and $N(O)\cap N(O')=\varnothing$.

Induction on skeleta, starting from the finite discrete $X^0$, then shows that every finite CW complex is Hausdorff.

**Fix.** 3.9(e) is retitled *(Hausdorff.)* (it was "a forward reference"). It asks for $S^n$, $S^1\times S^1$ and $\mathbb{RP}^n$ through (d) and 3.8, then guides the lemma in the steps above and the induction. It ends: "(Problem 11.8(b) gives a second proof, through normality.)" Two small consequential edits keep the text consistent:

- 3.9(c), "with equality when $X$ is Hausdorff", now adds "which by (e) is always the case";
- the Chapter 3 Core path bullet for 3.9 now says the complexes are compact and Hausdorff.

The star rating stays ★★, because the step is fully guided. **Solutions:** the S1 entry already proved the lemma; its notes now say that it follows the guided step, and that 11.8(b) is the second proof. **Ledger:** the forward-reference row "Every finite CW complex is Hausdorff (11.8(b))" is marked superseded. Note for the Chapter 11 drafter: outline §5 says 11.8(b) "completes 3.9(d)"; it should now be written as a second proof, compared with the direct one (ledger §§7, 9, 12).

### S3-1 (8.8 lead): accepted, with a sharpened tag

**Check.** The lead of 8.8 assumes a nonprincipal ultrafilter on $\mathbb N$, which exists only through 8.3(b), that is, through Zorn's lemma. Given $\mathcal U$, the proofs of (a)–(d) use no choice: (a) uses 8.5(a), which is choice-free. Part (e) is already tagged. The errata agent rightly flagged this as a convention question: tag where an ultrafilter is *constructed*, or also where one is *assumed*? The lead does more than assume $\mathcal U$: it points to 8.3(b) to supply one, which is an application of 8.3 in the sense of the rule in "Why nets and filters" ("Zorn's lemma enters through the ultrafilter lemma wherever 8.3 is applied").

**Fix.** Appended to the lead: *(Choice: Zorn, through [8.3](#problem-8-3)(b), for the existence of $\mathcal U$; once $\mathcal U$ is given, parts (a)–(d) use no choice.)* This wording records the use honestly without suggesting that (a)–(d) need choice, which matters for the proof ledger of 10.7. 8.7(b) is a conditional statement about a given nonprincipal ultrafilter and stays untagged. So do 9B's nonprincipal points and the Bridge before 8.6. The convention is put to the author as an open question (ledger §12). **Ledger:** the choice log row for Zorn through 8.3 now includes "8.8 (lead)", with this explanation. **Solutions:** the S3 remark on 8.8 now refers to the tag and notes that (e) uses Zorn again.

### S4-1 (Background before 10.5; 10.5(c)): accepted

**Check.** In (c), (a) and (b) give $f_n\to0$ in the hypothetical topology, hence $f_n\to0$ almost everywhere. Since $(f_n(t))$ converges for no $t$, the exceptional null set would be all of $[0,1]$. So the conclusion needs "$[0,1]$ is not null". The Background said that 10.5 "needs only" the definitions, and nothing in the book proves this fact or cites it (style guide §10, check 5). I verified the proposed proof:

1. Enlarge the $k$th interval by $(1-\lambda)2^{-k-1}$ to an open interval; the total length stays below $1$.
2. Compactness of $[0,1]$ (3.5(c)) gives a finite subcover.
3. A chain of overlapping open intervals from $0$ to beyond $1$ has total length $>b_r-a_1>1$.

**Fix.** The Background gains a guided paragraph with exactly this route, with a link to 3.5(c). 10.5(c) gains one guiding sentence: "Apply (a) to $(f_n)$ and the limit $0$, and use that $[0,1]$ is not null (Background)." The statements of 10.5(a)–(c) are unchanged, so Analysis Book I's citation of NF 7.5 (= 10.5) is unaffected. **Solutions:** the S4 entry already proved the lemma along this route; its header note is updated.

### S4-2 (9.9(d), 9.11(b), 10.3(b)): accepted

**Check.**

- **9.9(d):** concluding that $(\beta D,\iota)$ is a Stone–Čech compactification needs $\beta D$ compact (9.7(b): Zorn, through 8.5). Parts (a)–(c) are choice-free, since (a) uses only 8.5(a).
- **9.11(b):** surjectivity needs a continuous $h:\beta\mathbb N\to\mathbb R$ to be bounded, which comes from the compactness of $\beta\mathbb N$ (9.7).
- **10.3(b):** "deduce from 10.2 that it converges" uses the direction "Cauchy sequences converge ⇒ Cauchy nets converge", which goes through 10.2(b) and uses countable choice.

The ledger's choice log already noted the 10.3(b) dependence, but the text had no tag. The book's practice is to tag inherited uses (9.8(c), 9.10(b)).

**Fix.**

- 9.9(d) and 9.11(b) are tagged *(Choice: Zorn, through [9.7](#problem-9-7).)*
- 10.3(b) is tagged *(Choice: countable, through [10.2](#problem-10-2).)*
- The list of indirect countable-choice uses in "Why nets and filters" (Conventions) now includes "[10.3](#problem-10-3)(b) through [10.2](#problem-10-2)", so the list stays complete.

The optional remark for 10.2(c), that for $\mathbb R$ the choice is avoidable through the lim sup of 7.10(c), was not added to the book. The S4 solution of 10.2(c) already makes it, and the remark is recorded in the choice log. **Solutions:** the S4 entries already carried the tags; only the header note changed.

## Files changed

- `parts/Topology-Through-Problems-I-Part1-2-v1.md` (corrected in place): 2.1(d); 3.8(b); 3.9(c), (e); Chapter 3 Core path; "Why nets and filters" (Conventions, choice list); 8.8 lead; 9.9(d); 9.11(b); 10.3(b); Background before 10.5; 10.5(c).
- `solutions/Topology-Through-Problems-I-Solutions-S1-v1.md`: header errata notes; 2.1(d); 3.8 (note and $n=0$ remark); 3.9 (notes and "second proof" wording).
- `solutions/Topology-Through-Problems-I-Solutions-S3-v1.md`: 8.8 closing remark.
- `solutions/Topology-Through-Problems-I-Solutions-S4-v1.md`: header note; 10.5 note.
- `Topology-Through-Problems-I-Ledger-v1.md`:
  - header and §1 (solutions batch and errata status for the toolkit and Chapters 1–10);
  - §2 (rows 3.8, 3.9, 10.5);
  - §7 (CW Hausdorff row);
  - §8 (choice log: 8.8 lead, 9.9(d), 9.11(b), 10.3(b));
  - §9 (six change rows);
  - §11 (errata log, with every erratum and the S2 nil return);
  - §12 (two open questions);
  - §13 (optional notes for the exports map).
- `Topology-I-Exports-v1.md`: **not changed**. No export statement changed. E12's bold sentence in 2.1(d) is intact, and the parenthesis lies outside it. E11 and E13 were not touched. Two optional wording notes for the NF map rows (7.5 → 10.5, 5.8 → 8.8) are left for I-10 or I-19 in ledger §13.

## Style guide §10 checks (part file)

1. Links and anchors: 105 anchors, no duplicates, and every `](#…)` link resolves. The new links are to 1.6, 2.2, 3.5, 3.8, 2.3, 8.3, 9.7, 10.2 and 10.3.
2. Problem numbers are consecutive in Chapters 1–10. All 76 `problem-C-N` anchors match their headers.
3. Every problem, toolkit and exit header has a star rating. No rating changed.
4. Solutions coverage: no problem was added. Every changed ★★/★★★ problem (2.1, 3.8, 3.9, 8.8, 9.9, 9.11, 10.3, 10.5) has an entry, and each entry agrees with the corrected text.
5. No "as an input" phrasing. The new fact "$[0,1]$ is not null" is now proved (guided), not imported.
6. Nothing was renumbered, so there are no stale numbers.
7. I built a sample PDF of 2.1, 3.8–3.9, 8.8 and 10.3–10.5 with the pipeline's pandoc/XeLaTeX settings. Headers, stars, lists and math render correctly. Whole-book layout checks (page breaks per chapter and section) are left to final assembly.

## Open questions for the author

1. **Choice tags on assumed objects** (S3-1). 8.8's lead is now tagged for the *existence* of $\mathcal U$, with (a)–(d) marked choice-free. Conditional statements (8.7(b), 9B's nonprincipal points) stay untagged. Is this the intended convention?
2. **11.8(b) as a second proof** (S1-3). 3.9(e) now proves directly that finite CW complexes are Hausdorff. The Chapter 11 drafter should write 11.8(b) as a second proof, through normality, compared with the direct one, not as "completing 3.9(d)" as outline §5 says. Please confirm.
