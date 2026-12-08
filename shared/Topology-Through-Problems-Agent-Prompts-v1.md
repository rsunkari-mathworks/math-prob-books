# *Topology Through Problems*: agent prompts and attachment lists (v1)

*One block per agent session, in running order. For each session, start a new conversation, attach the files listed, paste the text in the box, and save what comes back. Volumes I and II can run in parallel.*

## 1. How to run the pipeline

**Keep one working folder** with the latest copy of every file. When an agent returns an updated file with the same name, such as the ledger or an exports table, the new copy replaces the old one. The ledger is how sessions talk to each other: **always attach the latest ledger**.

**The order matters within a volume.** Each chapter agent builds on the previous chapter and the ledger. Run the sessions of a volume in the order given. Sessions in different volumes don't depend on each other, apart from the two places noted in section 3.

**Session types:**

| Type | What it does | Writes solutions? |
|---|---|---|
| Chapter (or part) drafting | Drafts the problems; updates the ledger; lists what the solutions need | No |
| Editor | Makes a whole part consistent; checks the mathematics; confirms export numbers | No |
| Solutions | Writes hints and condensed solutions; records errata instead of hiding them | Yes |
| Errata | Verifies errata and fixes the book and solutions consistently, without renumbering | Only to keep solutions in line with fixes |
| Final assembly | Front and back matter, concatenation, exports table, PDFs, checks | No |

**Session counts.** Volume I has 19 sessions and Volume II has 39. That's a lot, but each session gets a job small enough to do thoroughly, which is the point.

**If an agent asks a question:** answer it. If the answer is a decision about the book, ask the agent to record it in the ledger's "Open questions" table with your answer.

**If a session's output looks thin**, for example missing bridges, bare "prove X" statements, or no worked examples: rerun it, and add the sentence "Depth matters more than speed; take the space you need."

**Files you start with (attach as listed):**

| File | What it is |
|---|---|
| `Topology-Through-Problems-I-General-Topology-Outline-v2.md` | Volume I plan and standing instructions (section 9) |
| `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md` | Volume II plan |
| `Topology-Through-Problems-I-Ledger-v1.md`, `Topology-Through-Problems-II-Ledger-v1.md` | The shared ledgers, pre-filled |
| `Category-Theory-Through-Problems-Style-Guide-v3.md` | The house style |
| `Topology-Book-Requirements-from-Analysis-Series-v1.md` | What the analysis books need (exports E1–E22) |
| `nets-and-filters-v2.md` | Source for Part II of Volume I |
| your *Nets and Filters* hints-and-solutions companion | Used by Volume I solutions batches S2–S4 |
| `Category-Theory-Through-Problems-v3.md` | Optional, for cross-references; large, so attach it only where listed |

**Message for the analysis agent** (send it before the analysis books cite topology numbers):

```text
The topology book is now two volumes. Volume I (General Topology) owns exports E1–E15, and Volume II (Algebraic Topology) owns E16–E22. Exports tables will be published as Topology-I-Exports-v1.md (first version, with the full Nets and Filters old → new numbering map and E11–E13, after Volume I, Parts I–II are edited; extended with the rest of E1–E15 after Part III is edited) and Topology-II-Exports-v1.md (E16–E20 after Volume II, Part I is edited; E21–E22 after Part II). The provisional locations are in section 8 of each outline. Please cite "Topology I" and "Topology II" with problem numbers, and treat numbers as provisional until the exports tables are published.
```

## 2. Volume I: General Topology

### I-1. Volume I: opening toolkit and Chapters 1–3 (Part I)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `nets-and-filters-v2.md`
- `Category-Theory-Through-Problems-v3.md` (optional; used for the cross-references to CT 4.2 and the 12B prerequisite)

**Paste:**

```text
You are drafting the opening toolkit and Chapters 1–3 (Part I) of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one session each, in order; you are the first.

Read section 9 of the attached outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md) first. Then read sections 1–5 of the outline for your chapters, sections 3–6 and 10 of the style guide (Category-Theory-Through-Problems-Style-Guide-v3.md), and the ledger. Section 2 of the requirements file lists the exports; E12 (first half) and E13 fall in your chapters. Part 0 of the attached Nets and Filters book supplies T1–T3, 1.5, 2.2 and 3.4: keep its content and adapt it to the house format.

Task: draft the toolkit and Chapters 1–3 exactly as planned in the outline, in the house format, with a Core proof path, definitions, worked examples, bridges and an Exit for each chapter.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch01-03-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch01-03-Notes-v1.md`

### I-2. Volume I: Part II (Chapters 4–10, the Nets and Filters conversion)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `nets-and-filters-v2.md`
- `Topology-Through-Problems-I-Ch01-03-v1.md`

**Paste:**

```text
You are converting the attached book *Nets and Filters* (nets-and-filters-v2.md) into Part II (Chapters 4–10) of *Topology Through Problems, Volume I: General Topology*. The author learned from this book and likes it: keep its text, order, examples and thesis intact. Change only what the integration rules in the outline's Part II section require.

Read the outline's Part II section closely: the integration rule, the numbering map, the labels-and-stars table, the edits where Part I already proved a result, and the exports. Also read section 9 of the outline, sections 3–6 and 10 of the style guide, and the ledger. The attached Part I file shows the voice and tells you what Part I already proved.

Task:
1. Renumber everything, including every cross-reference inside the text. Check each renumbered reference by hand: a script can mistake decimals in the mathematics for problem numbers.
2. Convert to the house format: problem headers with label and stars, bulleted lettered parts, anchors, a Core proof path and an Exit for each chapter.
3. Turn the book's Introduction into the section "Why nets and filters" at the start of Chapter 4, keeping the dictionary and the three-proofs table (renumbered).
4. Make the edits that point back to Part I.
5. Record every deviation from the original text in the ledger.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch04-10-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch04-10-Notes-v1.md`

### I-3. Volume I: editor pass on Parts I–II (toolkit and Chapters 1–10)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Ch01-03-v1.md`
- `Topology-Through-Problems-I-Ch04-10-v1.md`
- all the Notes files for these chapters

**Paste:**

```text
You are the editor for Parts I–II (toolkit and Chapters 1–10) of *Topology Through Problems, Volume I: General Topology*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md): its rules for editor agents apply to you. Read the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger.
7. Do not write solutions.
Also check that Part II still reads like the original Nets and Filters book; the author values its voice.
Then publish the first version of the exports table, `Topology-I-Exports-v1.md`, as described in section 8 of the outline. It contains: (i) the complete old → new numbering map for every Nets and Filters problem, from Part 0 to the Epilogue, in a table with columns NF number | New number | Notes (any deviation); the analysis series cites NF 1.7 and 7.5 (now 4.7 and 10.5); (ii) exports E11, E12 and E13, in the format of section 5 of the requirements file (Export, Exact statement as proved, Problem number, Hypotheses actually used, Consumed by). Once published, these numbers must stay stable.

Run the style guide's section 10 checks on the merged part.
```

**Expect back:**

- `Topology-Through-Problems-I-Part1-2-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Part1-2-Editor-Report-v1.md` (what you changed and why; remaining concerns)
- `Topology-I-Exports-v1.md`

### I-4. Volume I: Chapter 11. Separation axioms and Urysohn's lemma

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 12E prerequisites (Urysohn, cube embedding))
- `Topology-Through-Problems-I-Part1-2-v1.md` (the edited Parts I–II)

**Paste:**

```text
You are drafting Chapter 11 ("Separation axioms and Urysohn's lemma") of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the outline: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-I-General-Topology-Outline-v2.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 11 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E1, E2, E4. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger.
The reader has forgotten Urysohn's lemma and Tietze's theorem: build them carefully from scratch, with a bridge.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch11-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch11-Notes-v1.md`

### I-5. Volume I: Chapter 12. Metrization and paracompactness

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Ch11-v1.md`

**Paste:**

```text
You are drafting Chapter 12 ("Metrization and paracompactness") of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the outline: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-I-General-Topology-Outline-v2.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 12 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E6. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger.
The reader has forgotten Munkres Chapter 6 (metrization and paracompactness): no step may be left to recall.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch12-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch12-Notes-v1.md`

### I-6. Volume I: Chapter 13. Locally compact Hausdorff spaces

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Ch12-v1.md`

**Paste:**

```text
You are drafting Chapter 13 ("Locally compact Hausdorff spaces") of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the outline: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-I-General-Topology-Outline-v2.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 13 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E3, E5, E7, E8. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger.
For E8 (13.5), state and prove the explicit exhaustion both for an open subset of R^d and for an open subset of C, exactly as in the outline: Analysis Book I uses the R^d form (its Problem 2.5) and Analysis Book II the C form.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch13-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch13-Notes-v1.md`

### I-7. Volume I: Chapter 14. Function spaces and Ascoli's theorem

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 8.8(d))
- `Topology-Through-Problems-I-Ch13-v1.md`

**Paste:**

```text
You are drafting Chapter 14 ("Function spaces and Ascoli's theorem") of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the outline: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-I-General-Topology-Outline-v2.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 14 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E9, E10. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger.
Lemmas A and B in 14.4 are the reader's own open exercises. Make them full problems, with enough guidance to be done independently.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch14-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch14-Notes-v1.md`

### I-8. Volume I: Chapter 15. The Stone–Čech compactification

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 12.15)
- `Topology-Through-Problems-I-Ch14-v1.md`

**Paste:**

```text
You are drafting Chapter 15 ("The Stone–Čech compactification") of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the outline: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-I-General-Topology-Outline-v2.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 15 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E14. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch15-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch15-Notes-v1.md`

### I-9. Volume I: Chapter 16. Uniform spaces

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Ch15-v1.md`

**Paste:**

```text
You are drafting Chapter 16 ("Uniform spaces") of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the outline: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-I-General-Topology-Outline-v2.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 16 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E15. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-I-Ch16-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Ch16-Notes-v1.md`

### I-10. Volume I: editor pass on Part III (Chapters 11–16)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Ch11-v1.md`
- `Topology-Through-Problems-I-Ch12-v1.md`
- `Topology-Through-Problems-I-Ch13-v1.md`
- `Topology-Through-Problems-I-Ch14-v1.md`
- `Topology-Through-Problems-I-Ch15-v1.md`
- `Topology-Through-Problems-I-Ch16-v1.md`
- `Topology-I-Exports-v1.md`
- all the Notes files for these chapters

**Paste:**

```text
You are the editor for Part III (Chapters 11–16) of *Topology Through Problems, Volume I: General Topology*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md): its rules for editor agents apply to you. Read the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger.
7. Do not write solutions.
Then extend the attached exports table `Topology-I-Exports-v1.md` (first published by the Parts I–II editor) with E1–E10, E14 and E15, in the same format, keeping the Nets and Filters numbering map and the E11–E13 rows unchanged. The analysis agent is waiting for these numbers (Book I imports E3, E4, E8, E10 and E11): once published they must stay stable.

Run the style guide's section 10 checks on the merged part.
```

**Expect back:**

- `Topology-Through-Problems-I-Part3-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Part3-Editor-Report-v1.md` (what you changed and why; remaining concerns)
- `Topology-I-Exports-v1.md`

### I-11. Volume I: solutions, batch S1 (toolkit and Chapters 1–3)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Part1-2-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for the opening toolkit and Chapters 1–3 of *Topology Through Problems, Volume I: General Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-I-Solutions-S1-v1.md`
- `Topology-Through-Problems-I-Errata-S1-v1.md` (a table; empty if no errata)

### I-12. Volume I: solutions, batch S2 (Chapters 4–6)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Part1-2-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-I-Ledger-v1.md`
- your *Nets and Filters* hints-and-solutions companion
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 4–6 (the first chapters of the Nets and Filters part) of *Topology Through Problems, Volume I: General Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Also attached is the author's original Nets and Filters companion. Adapt its hints and solutions, renumbered by the numbering map in the outline's Part II section, and add entries wherever the house coverage rule requires more. Keep its good proofs; improve unclear ones.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-I-Solutions-S2-v1.md`
- `Topology-Through-Problems-I-Errata-S2-v1.md` (a table; empty if no errata)

### I-13. Volume I: solutions, batch S3 (Chapters 7–8)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Part1-2-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-I-Ledger-v1.md`
- your *Nets and Filters* hints-and-solutions companion
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 7–8 of *Topology Through Problems, Volume I: General Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Adapt the author's Nets and Filters companion, as in batch S2.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-I-Solutions-S3-v1.md`
- `Topology-Through-Problems-I-Errata-S3-v1.md` (a table; empty if no errata)

### I-14. Volume I: solutions, batch S4 (Chapters 9–10)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Part1-2-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-I-Ledger-v1.md`
- your *Nets and Filters* hints-and-solutions companion
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 9–10 of *Topology Through Problems, Volume I: General Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Adapt the author's Nets and Filters companion, as in batch S2.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-I-Solutions-S4-v1.md`
- `Topology-Through-Problems-I-Errata-S4-v1.md` (a table; empty if no errata)

### I-15. Volume I: solutions, batch S5 (Chapters 11–13)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Part3-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 11–13 of *Topology Through Problems, Volume I: General Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

These chapters contain exports to the analysis series. Check especially that each export is proved in the form the requirements file states.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-I-Solutions-S5-v1.md`
- `Topology-Through-Problems-I-Errata-S5-v1.md` (a table; empty if no errata)

### I-16. Volume I: solutions, batch S6 (Chapters 14–16)

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Part3-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 14–16 of *Topology Through Problems, Volume I: General Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

These chapters contain exports; check them as in batch S5.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-I-Solutions-S6-v1.md`
- `Topology-Through-Problems-I-Errata-S6-v1.md` (a table; empty if no errata)

### I-17. Volume I: errata pass on Parts I–II

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Through-Problems-I-Part1-2-v1.md`
- `Topology-Through-Problems-I-Solutions-S1-v1.md`
- `Topology-Through-Problems-I-Solutions-S2-v1.md`
- `Topology-Through-Problems-I-Solutions-S3-v1.md`
- `Topology-Through-Problems-I-Solutions-S4-v1.md`
- `Topology-Through-Problems-I-Errata-S1-v1.md`
- `Topology-Through-Problems-I-Errata-S2-v1.md`
- `Topology-Through-Problems-I-Errata-S3-v1.md`
- `Topology-Through-Problems-I-Errata-S4-v1.md`

**Paste:**

```text
You are applying errata to Parts I–II of *Topology Through Problems, Volume I: General Topology*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report for the analysis agent. Log every erratum (accepted or rejected) in the ledger's errata log. Run the style guide's section 10 checks.
```

**Expect back:**

- `Topology-Through-Problems-I-Part1-2-v1.md` (corrected)
- the corrected solutions files
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Errata-Report-Parts-v1.md` (accepted, rejected, and why)

### I-18. Volume I: errata pass on Part III

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Through-Problems-I-Part3-v1.md`
- `Topology-Through-Problems-I-Solutions-S5-v1.md`
- `Topology-Through-Problems-I-Solutions-S6-v1.md`
- `Topology-Through-Problems-I-Errata-S5-v1.md`
- `Topology-Through-Problems-I-Errata-S6-v1.md`

**Paste:**

```text
You are applying errata to Part III of *Topology Through Problems, Volume I: General Topology*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report for the analysis agent. Log every erratum (accepted or rejected) in the ledger's errata log. Run the style guide's section 10 checks.
```

**Expect back:**

- `Topology-Through-Problems-I-Part3-v1.md` (corrected)
- the corrected solutions files
- `Topology-Through-Problems-I-Ledger-v1.md` (updated)
- `Topology-Through-Problems-I-Errata-Report-Part-v1.md` (accepted, rejected, and why)

### I-19. Volume I: final assembly

**Attach:**

- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-I-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Part1-2-v1.md`
- `Topology-Through-Problems-I-Part3-v1.md`
- `Topology-Through-Problems-I-Solutions-S1-v1.md`
- `Topology-Through-Problems-I-Solutions-S2-v1.md`
- `Topology-Through-Problems-I-Solutions-S3-v1.md`
- `Topology-Through-Problems-I-Solutions-S4-v1.md`
- `Topology-Through-Problems-I-Solutions-S5-v1.md`
- `Topology-Through-Problems-I-Solutions-S6-v1.md`

**Paste:**

```text
You are assembling *Topology Through Problems, Volume I: General Topology* from its edited and corrected parts. Section 9 of the Volume I outline ("Final assembly") lists your tasks.

1. Write the front matter as specified in section 4 of the outline: the introduction with its required tables (mapping tables; list of choice uses), How to use this book, Reading routes, and Contents.
2. Write the back matter: Cited theorems, Pattern atlas, Notation index, Exports, Further reading.
3. Concatenate everything into `Topology-Through-Problems-I-v1.md`.
4. Concatenate the solutions batches into `Topology-Through-Problems-I-Hints-and-Solutions-v1.md`, with a "How to use this file" opening.
5. Re-issue the exports table if anything changed.
6. Build three PDFs with the pipeline in section 9 of the style guide, using \doctitleshort{Topology Through Problems I}: the book (a new page for every chapter and sub-topic), the workbook (every problem on its own page with workspace), and the solutions.
7. Run every check in section 10 of the style guide across the whole volume, render sample pages, and look at them.

Do not change any mathematics, except to fix a clear typo; report anything else you find.
```

**Expect back:**

- `Topology-Through-Problems-I-v1.md` and `.pdf`
- `Topology-Through-Problems-I-Workbook-v1.pdf`
- `Topology-Through-Problems-I-Hints-and-Solutions-v1.md` and `.pdf`
- `Topology-I-Exports-v1.md` (final)
- a short report of the checks

## 3. Volume II: Algebraic Topology

Volume II can run in parallel with Volume I. Its chapter agents only need Volume I's ledger for the exact statements of imported results, and its final assembly needs Volume I's confirmed numbers.

### II-1. Volume II: Chapter 1. Homotopy and cell complexes (Hatcher, Ch. 0)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (latest; for the exact statements of imported Volume I results)
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 2.9)
- (nothing further: this is the first chapter)

**Paste:**

```text
You are drafting Chapter 1 ("Homotopy and cell complexes (Hatcher, Ch. 0)") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 1 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch01-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch01-Notes-v1.md`

### II-2. Volume II: Chapter 2. The fundamental group

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 2.8, 8.7)
- `Topology-Through-Problems-II-Ch01-v1.md`

**Paste:**

```text
You are drafting Chapter 2 ("The fundamental group") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 2 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E16. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger. Analysis Book II depends on them.
This chapter re-proves material from the category theory book. Re-prove it in full (repetition across books is intended), in this book's voice, and cross-reference the CT problem.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch02-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch02-Notes-v1.md`

### II-3. Volume II: Chapter 3. Covering spaces, logarithms, and the circle

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (latest; for the exact statements of imported Volume I results)
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 12H prerequisites, 12.23)
- `Topology-Through-Problems-II-Ch02-v1.md`

**Paste:**

```text
You are drafting Chapter 3 ("Covering spaces, logarithms, and the circle") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 3 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E17, E18, E19, E20. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger. Analysis Book II depends on them.
This chapter re-proves material from the category theory book. Re-prove it in full (repetition across books is intended), in this book's voice, and cross-reference the CT problem.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch03-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch03-Notes-v1.md`

### II-4. Volume II: Chapter 4. Van Kampen's theorem

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (latest; for the exact statements of imported Volume I results)
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 12.4–12.6)
- `Topology-Through-Problems-II-Ch03-v1.md`

**Paste:**

```text
You are drafting Chapter 4 ("Van Kampen's theorem") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 4 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter re-proves material from the category theory book. Re-prove it in full (repetition across books is intended), in this book's voice, and cross-reference the CT problem.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch04-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch04-Notes-v1.md`

### II-5. Volume II: Chapter 5. Classification of covering spaces

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 12.22–12.25)
- `Topology-Through-Problems-II-Ch04-v1.md`

**Paste:**

```text
You are drafting Chapter 5 ("Classification of covering spaces") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 5 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter re-proves material from the category theory book. Re-prove it in full (repetition across books is intended), in this book's voice, and cross-reference the CT problem.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch05-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch05-Notes-v1.md`

### II-6. Volume II: Chapter 6. Graphs, free groups, and $K(G,1)$ spaces (Munkres Ch. 14; Hatcher 1.A–1.B)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 10.8(e), 11.8)
- `Topology-Through-Problems-II-Ch05-v1.md`

**Paste:**

```text
You are drafting Chapter 6 ("Graphs, free groups, and $K(G,1)$ spaces (Munkres Ch. 14; Hatcher 1.A–1.B)") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 6 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch06-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch06-Notes-v1.md`

### II-7. Volume II: editor pass on Part I (Chapters 1–6)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch01-v1.md`
- `Topology-Through-Problems-II-Ch02-v1.md`
- `Topology-Through-Problems-II-Ch03-v1.md`
- `Topology-Through-Problems-II-Ch04-v1.md`
- `Topology-Through-Problems-II-Ch05-v1.md`
- `Topology-Through-Problems-II-Ch06-v1.md`
- all the Notes files for these chapters

**Paste:**

```text
You are the editor for Part I (Chapters 1–6) of *Topology Through Problems, Volume II: Algebraic Topology*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the outline (Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md and section 9 of the Volume I outline it refers to): its rules for editor agents apply to you. Read the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger.
7. Do not write solutions.
Then publish the exports table `Topology-II-Exports-v1.md` for E16–E20, in the format of section 5 of the requirements file. E21 and E22 are added after Part II is edited. The analysis agent is waiting for these numbers: once published they must stay stable.

Run the style guide's section 10 checks on the merged part.
```

**Expect back:**

- `Topology-Through-Problems-II-Part1-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Part1-Editor-Report-v1.md` (what you changed and why; remaining concerns)
- `Topology-II-Exports-v1.md`

### II-8. Volume II: Chapter 7. Singular homology

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (latest; for the exact statements of imported Volume I results)
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 10.1, 12.16–12.17)
- `Topology-Through-Problems-II-Part1-v1.md` (the edited previous part)

**Paste:**

```text
You are drafting Chapter 7 ("Singular homology") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 7 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E21. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger. Analysis Book II depends on them.
This chapter re-proves material from the category theory book. Re-prove it in full (repetition across books is intended), in this book's voice, and cross-reference the CT problem.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch07-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch07-Notes-v1.md`

### II-9. Volume II: Chapter 8. Homology in Euclidean space (Munkres Ch. 10; Hatcher 2.B)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch07-v1.md`

**Paste:**

```text
You are drafting Chapter 8 ("Homology in Euclidean space (Munkres Ch. 10; Hatcher 2.B)") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 8 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch08-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch08-Notes-v1.md`

### II-10. Volume II: Chapter 9. CW complexes and cellular homology

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-II-Ch08-v1.md`

**Paste:**

```text
You are drafting Chapter 9 ("CW complexes and cellular homology") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 9 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

This chapter contains the analysis-series exports E22. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger. Analysis Book II depends on them.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch09-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch09-Notes-v1.md`

### II-11. Volume II: Chapter 10. Simplicial methods and the Lefschetz fixed point theorem

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch09-v1.md`

**Paste:**

```text
You are drafting Chapter 10 ("Simplicial methods and the Lefschetz fixed point theorem") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 10 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch10-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch10-Notes-v1.md`

### II-12. Volume II: Chapter 11. Homology with coefficients

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 10.4)
- `Topology-Through-Problems-II-Ch10-v1.md`

**Paste:**

```text
You are drafting Chapter 11 ("Homology with coefficients") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 11 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch11-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch11-Notes-v1.md`

### II-13. Volume II: editor pass on Part II (Chapters 7–11)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch07-v1.md`
- `Topology-Through-Problems-II-Ch08-v1.md`
- `Topology-Through-Problems-II-Ch09-v1.md`
- `Topology-Through-Problems-II-Ch10-v1.md`
- `Topology-Through-Problems-II-Ch11-v1.md`
- all the Notes files for these chapters

**Paste:**

```text
You are the editor for Part II (Chapters 7–11) of *Topology Through Problems, Volume II: Algebraic Topology*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the outline (Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md and section 9 of the Volume I outline it refers to): its rules for editor agents apply to you. Read the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger.
7. Do not write solutions.
Then add E21 and E22 to `Topology-II-Exports-v1.md` (attach the current copy).

Run the style guide's section 10 checks on the merged part.
```

**Expect back:**

- `Topology-Through-Problems-II-Part2-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Part2-Editor-Report-v1.md` (what you changed and why; remaining concerns)

### II-14. Volume II: Chapter 12. Cohomology and universal coefficients

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 10.5)
- `Topology-Through-Problems-II-Part2-v1.md` (the edited previous part)

**Paste:**

```text
You are drafting Chapter 12 ("Cohomology and universal coefficients") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 12 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch12-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch12-Notes-v1.md`

### II-15. Volume II: Chapter 13. Cup products and cohomology rings

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch12-v1.md`

**Paste:**

```text
You are drafting Chapter 13 ("Cup products and cohomology rings") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 13 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

Verify every Hatcher theorem number you cite against Hatcher's book. Numbers in the outline marked '?' or given from memory are provisional.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch13-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch13-Notes-v1.md`

### II-16. Volume II: Chapter 14. Manifolds and Poincaré duality

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch13-v1.md`

**Paste:**

```text
You are drafting Chapter 14 ("Manifolds and Poincaré duality") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 14 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

Verify every Hatcher theorem number you cite against Hatcher's book. Numbers in the outline marked '?' or given from memory are provisional.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch14-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch14-Notes-v1.md`

### II-17. Volume II: Chapter 15. Duality in Euclidean space and nonembedding

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch14-v1.md`

**Paste:**

```text
You are drafting Chapter 15 ("Duality in Euclidean space and nonembedding") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 15 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch15-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch15-Notes-v1.md`

### II-18. Volume II: editor pass on Part III (Chapters 12–15)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch12-v1.md`
- `Topology-Through-Problems-II-Ch13-v1.md`
- `Topology-Through-Problems-II-Ch14-v1.md`
- `Topology-Through-Problems-II-Ch15-v1.md`
- all the Notes files for these chapters

**Paste:**

```text
You are the editor for Part III (Chapters 12–15) of *Topology Through Problems, Volume II: Algebraic Topology*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the outline (Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md and section 9 of the Volume I outline it refers to): its rules for editor agents apply to you. Read the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger.
7. Do not write solutions.

Run the style guide's section 10 checks on the merged part.
```

**Expect back:**

- `Topology-Through-Problems-II-Part3-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Part3-Editor-Report-v1.md` (what you changed and why; remaining concerns)

### II-19. Volume II: Chapter 16. Higher homotopy groups

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 8.7, 8.9)
- `Topology-Through-Problems-II-Part3-v1.md` (the edited previous part)

**Paste:**

```text
You are drafting Chapter 16 ("Higher homotopy groups") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 16 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch16-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch16-Notes-v1.md`

### II-20. Volume II: Chapter 17. Fibrations and fiber bundles

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (latest; for the exact statements of imported Volume I results)
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 8.9)
- `Topology-Through-Problems-II-Ch16-v1.md`

**Paste:**

```text
You are drafting Chapter 17 ("Fibrations and fiber bundles") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 17 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch17-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch17-Notes-v1.md`

### II-21. Volume II: Chapter 18. Excision, suspension, and the Hurewicz theorem

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch17-v1.md`

**Paste:**

```text
You are drafting Chapter 18 ("Excision, suspension, and the Hurewicz theorem") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 18 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch18-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch18-Notes-v1.md`

### II-22. Volume II: Chapter 19. Eilenberg–MacLane spaces and representability

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Category-Theory-Through-Problems-v3.md` (optional; for the cross-reference to CT 3.5, 11.8)
- `Topology-Through-Problems-II-Ch18-v1.md`

**Paste:**

```text
You are drafting Chapter 19 ("Eilenberg–MacLane spaces and representability") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 19 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.


Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch19-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch19-Notes-v1.md`

### II-23. Volume II: Chapter 20. Steenrod squares

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch19-v1.md`

**Paste:**

```text
You are drafting Chapter 20 ("Steenrod squares") of *Topology Through Problems, Volume II: Algebraic Topology*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of the Volume I outline (Topology-Through-Problems-I-General-Topology-Outline-v2.md), which this volume follows: these are your standing instructions. Then read your chapter's entry in section 5 of Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter 20 as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.

For 20.1, decide between citing the existence of Steenrod squares and giving a guided outline of the construction with the hard steps cited. Record the decision in the ledger.

Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table.
```

**Expect back:**

- `Topology-Through-Problems-II-Ch20-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Ch20-Notes-v1.md`

### II-24. Volume II: editor pass on Part IV (Chapters 16–20)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Ch16-v1.md`
- `Topology-Through-Problems-II-Ch17-v1.md`
- `Topology-Through-Problems-II-Ch18-v1.md`
- `Topology-Through-Problems-II-Ch19-v1.md`
- `Topology-Through-Problems-II-Ch20-v1.md`
- all the Notes files for these chapters

**Paste:**

```text
You are the editor for Part IV (Chapters 16–20) of *Topology Through Problems, Volume II: Algebraic Topology*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the outline (Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md and section 9 of the Volume I outline it refers to): its rules for editor agents apply to you. Read the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger.
7. Do not write solutions.

Run the style guide's section 10 checks on the merged part.
```

**Expect back:**

- `Topology-Through-Problems-II-Part4-v1.md`
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Part4-Editor-Report-v1.md` (what you changed and why; remaining concerns)

### II-25. Volume II: solutions, batch S1 (Chapters 1–2)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part1-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 1–2 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S1-v1.md`
- `Topology-Through-Problems-II-Errata-S1-v1.md` (a table; empty if no errata)

### II-26. Volume II: solutions, batch S2 (Chapter 3)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part1-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapter 3 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

These chapters contain exports to the analysis series; check them against the requirements file.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S2-v1.md`
- `Topology-Through-Problems-II-Errata-S2-v1.md` (a table; empty if no errata)

### II-27. Volume II: solutions, batch S3 (Chapters 4–5)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part1-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 4–5 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S3-v1.md`
- `Topology-Through-Problems-II-Errata-S3-v1.md` (a table; empty if no errata)

### II-28. Volume II: solutions, batch S4 (Chapter 6)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part1-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapter 6 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S4-v1.md`
- `Topology-Through-Problems-II-Errata-S4-v1.md` (a table; empty if no errata)

### II-29. Volume II: solutions, batch S5 (Chapters 7–8)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part2-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 7–8 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

These chapters contain exports to the analysis series; check them against the requirements file.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S5-v1.md`
- `Topology-Through-Problems-II-Errata-S5-v1.md` (a table; empty if no errata)

### II-30. Volume II: solutions, batch S6 (Chapters 9–11)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part2-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 9–11 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

These chapters contain exports to the analysis series; check them against the requirements file.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S6-v1.md`
- `Topology-Through-Problems-II-Errata-S6-v1.md` (a table; empty if no errata)

### II-31. Volume II: solutions, batch S7 (Chapters 12–13)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part3-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 12–13 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S7-v1.md`
- `Topology-Through-Problems-II-Errata-S7-v1.md` (a table; empty if no errata)

### II-32. Volume II: solutions, batch S8 (Chapters 14–15)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part3-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 14–15 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S8-v1.md`
- `Topology-Through-Problems-II-Errata-S8-v1.md` (a table; empty if no errata)

### II-33. Volume II: solutions, batch S9 (Chapters 16–17)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part4-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 16–17 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S9-v1.md`
- `Topology-Through-Problems-II-Errata-S9-v1.md` (a table; empty if no errata)

### II-34. Volume II: solutions, batch S10 (Chapters 18–20)

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Part4-v1.md`
- the Notes files for these chapters
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)

**Paste:**

```text
You are writing the hints and condensed solutions for Chapters 18–20 of *Topology Through Problems, Volume II: Algebraic Topology*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.

Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.
```

**Expect back:**

- `Topology-Through-Problems-II-Solutions-S10-v1.md`
- `Topology-Through-Problems-II-Errata-S10-v1.md` (a table; empty if no errata)

### II-35. Volume II: errata pass on Part I

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-II-Part1-v1.md`
- `Topology-Through-Problems-II-Solutions-S1-v1.md`
- `Topology-Through-Problems-II-Solutions-S2-v1.md`
- `Topology-Through-Problems-II-Solutions-S3-v1.md`
- `Topology-Through-Problems-II-Solutions-S4-v1.md`
- `Topology-Through-Problems-II-Errata-S1-v1.md`
- `Topology-Through-Problems-II-Errata-S2-v1.md`
- `Topology-Through-Problems-II-Errata-S3-v1.md`
- `Topology-Through-Problems-II-Errata-S4-v1.md`

**Paste:**

```text
You are applying errata to Part I of *Topology Through Problems, Volume II: Algebraic Topology*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report for the analysis agent. Log every erratum (accepted or rejected) in the ledger's errata log. Run the style guide's section 10 checks.
```

**Expect back:**

- `Topology-Through-Problems-II-Part1-v1.md` (corrected)
- the corrected solutions files
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Errata-Report-Part-v1.md` (accepted, rejected, and why)

### II-36. Volume II: errata pass on Part II

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-II-Part2-v1.md`
- `Topology-Through-Problems-II-Solutions-S5-v1.md`
- `Topology-Through-Problems-II-Solutions-S6-v1.md`
- `Topology-Through-Problems-II-Errata-S5-v1.md`
- `Topology-Through-Problems-II-Errata-S6-v1.md`

**Paste:**

```text
You are applying errata to Part II of *Topology Through Problems, Volume II: Algebraic Topology*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report for the analysis agent. Log every erratum (accepted or rejected) in the ledger's errata log. Run the style guide's section 10 checks.
```

**Expect back:**

- `Topology-Through-Problems-II-Part2-v1.md` (corrected)
- the corrected solutions files
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Errata-Report-Part-v1.md` (accepted, rejected, and why)

### II-37. Volume II: errata pass on Part III

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-II-Part3-v1.md`
- `Topology-Through-Problems-II-Solutions-S7-v1.md`
- `Topology-Through-Problems-II-Solutions-S8-v1.md`
- `Topology-Through-Problems-II-Errata-S7-v1.md`
- `Topology-Through-Problems-II-Errata-S8-v1.md`

**Paste:**

```text
You are applying errata to Part III of *Topology Through Problems, Volume II: Algebraic Topology*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report for the analysis agent. Log every erratum (accepted or rejected) in the ledger's errata log. Run the style guide's section 10 checks.
```

**Expect back:**

- `Topology-Through-Problems-II-Part3-v1.md` (corrected)
- the corrected solutions files
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Errata-Report-Part-v1.md` (accepted, rejected, and why)

### II-38. Volume II: errata pass on Part IV

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Through-Problems-II-Part4-v1.md`
- `Topology-Through-Problems-II-Solutions-S9-v1.md`
- `Topology-Through-Problems-II-Solutions-S10-v1.md`
- `Topology-Through-Problems-II-Errata-S9-v1.md`
- `Topology-Through-Problems-II-Errata-S10-v1.md`

**Paste:**

```text
You are applying errata to Part IV of *Topology Through Problems, Volume II: Algebraic Topology*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report for the analysis agent. Log every erratum (accepted or rejected) in the ledger's errata log. Run the style guide's section 10 checks.
```

**Expect back:**

- `Topology-Through-Problems-II-Part4-v1.md` (corrected)
- the corrected solutions files
- `Topology-Through-Problems-II-Ledger-v1.md` (updated)
- `Topology-Through-Problems-II-Errata-Report-Part-v1.md` (accepted, rejected, and why)

### II-39. Volume II: final assembly

**Attach:**

- `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- `Topology-Through-Problems-II-Ledger-v1.md`
- `Topology-Book-Requirements-from-Analysis-Series-v1.md`
- `Topology-Through-Problems-I-General-Topology-Outline-v2.md`
- `Topology-Through-Problems-II-Part1-v1.md`
- `Topology-Through-Problems-II-Part2-v1.md`
- `Topology-Through-Problems-II-Part3-v1.md`
- `Topology-Through-Problems-II-Part4-v1.md`
- `Topology-Through-Problems-II-Solutions-S1-v1.md`
- `Topology-Through-Problems-II-Solutions-S2-v1.md`
- `Topology-Through-Problems-II-Solutions-S3-v1.md`
- `Topology-Through-Problems-II-Solutions-S4-v1.md`
- `Topology-Through-Problems-II-Solutions-S5-v1.md`
- `Topology-Through-Problems-II-Solutions-S6-v1.md`
- `Topology-Through-Problems-II-Solutions-S7-v1.md`
- `Topology-Through-Problems-II-Solutions-S8-v1.md`
- `Topology-Through-Problems-II-Solutions-S9-v1.md`
- `Topology-Through-Problems-II-Solutions-S10-v1.md`
- `Topology-Through-Problems-I-Ledger-v1.md` (final; for the imports table)

**Paste:**

```text
You are assembling *Topology Through Problems, Volume II: Algebraic Topology* from its edited and corrected parts. Section 9 of the Volume I outline ("Final assembly") lists your tasks.

1. Write the front matter as specified in section 4 of the outline: the introduction with its required tables (mapping tables; imports from Volume I, using the confirmed Volume I numbers from its ledger), How to use this book, Reading routes, and Contents.
2. Write the back matter: Cited theorems, Pattern atlas, Notation index, Exports, Further reading.
3. Concatenate everything into `Topology-Through-Problems-II-v1.md`.
4. Concatenate the solutions batches into `Topology-Through-Problems-II-Hints-and-Solutions-v1.md`, with a "How to use this file" opening.
5. Re-issue the exports table if anything changed.
6. Build three PDFs with the pipeline in section 9 of the style guide, using \doctitleshort{Topology Through Problems II}: the book (a new page for every chapter and sub-topic), the workbook (every problem on its own page with workspace), and the solutions.
7. Run every check in section 10 of the style guide across the whole volume, render sample pages, and look at them.

Do not change any mathematics, except to fix a clear typo; report anything else you find.
```

**Expect back:**

- `Topology-Through-Problems-II-v1.md` and `.pdf`
- `Topology-Through-Problems-II-Workbook-v1.pdf`
- `Topology-Through-Problems-II-Hints-and-Solutions-v1.md` and `.pdf`
- `Topology-II-Exports-v1.md` (final)
- a short report of the checks
