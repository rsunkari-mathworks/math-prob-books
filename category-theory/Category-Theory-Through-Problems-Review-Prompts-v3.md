# *Category Theory Through Problems*: independent review, agent prompts (v3)

*One agent wrote the book and its solutions and edited both through three versions. These sessions give it an independent review. Each reviewer finds problems and records them without rewriting anything. One agent then applies the agreed fixes as v4, and a solutions agent brings the solutions file up to v4. For each session, start a new conversation, attach the files listed, paste the text in the box, and save what comes back.*

## How to run it

1. **Reviews R1–R6** are independent of each other and can run in any order, or all at once.
2. **Session A (errata)** runs after all six reviews are back. It produces book v4.
3. **Session B (solutions)** runs after A. It produces solutions v4 and its PDF.
4. **Session C (final check)** is optional and runs after B.

**Rule for everyone: no renumbering.** The topology and analysis books cite this book's problem numbers. A fix that seems to need a new problem goes in as a new lettered part, or the reviewer proposes it as a suggestion instead.

**Files you start with:**

| File | Notes |
|---|---|
| `Category-Theory-Through-Problems-v3.md` | The book (large; attach it whole to every reviewer) |
| `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` | The solutions; it lacks the v3 additions |
| `Category-Theory-Through-Problems-v3-Changes.md` | What v3 added, and the solutions still needed |
| `Category-Theory-Through-Problems-Style-Guide-v3.md` | The house style |

## The common reviewer prompt

Each reviewer gets the same text, with its own chunk filled in. The six chunks:

| Session | Chunk to review | Notes for the reviewer |
|---|---|---|
| R1 | Front matter, opening toolkit, Chapters 1–4 | Also check the introduction's claims (roadmap, running examples, strand table, routes) against the chapters |
| R2 | Chapters 5–7 | 5.8 and the Galois prerequisites are long; check them line by line |
| R3 | Chapters 8–11 | Includes the new 8.9 and 11.8; 8.8(c) and 8.8(d) are delicate point-set arguments |
| R4 | Chapter 12, sections 12A–12E | Algebra, van Kampen, sheaves, affine schemes, ultrafilters |
| R5 | Chapter 12, sections 12F–12H, and the back matter | Includes 12.23(d); also check the Cited theorems table, Pattern atlas and Notation index against the whole book |
| R6 | Chapter 12, section 12I (smooth manifolds), and its prerequisites | The heaviest section; check the analysis (inverse function theorem, partitions of unity, Poincaré lemma) at Warner's level of rigor |

**Attach (every reviewer):**

- `Category-Theory-Through-Problems-v3.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md`
- `Category-Theory-Through-Problems-v3-Changes.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`

**Paste** (replace `R?` and the chunk in the first paragraph):

```text
You are an independent reviewer of the problem book *Category Theory Through Problems* (third edition). The book teaches category theory through guided proofs while developing several areas of mathematics in parallel. One agent wrote the book and its solutions file; you have not seen it before, and your independence is the point. You are reviewer R?, responsible for: [CHUNK]. Read the rest of the book only as needed to check cross-references and dependencies.

Your job is to find problems, not to rewrite. For every problem, lettered part, prerequisite problem, bridge, worked example and exit in your chunk:
1. Work it. Privately sketch a proof. Is the statement true as written? Are all hypotheses present? Does each guided step actually lead to the result? Could the intended reader (an advanced undergraduate or beginning graduate student with the stated background) do it from what the book has supplied so far?
2. Compare it with its entry in the solutions file, if there is one. Does the solution prove the statement as written? Is it correct? For the v3 additions listed in the changes file there is no solution yet; review the statements only.
3. Check the cross-references (does "compare 5.6(c)" point to the right thing?), the star rating, and the label (is a "Two proofs" problem really two different proofs, and is its comparison honest?).
4. Check the style guide's conventions only where a violation would confuse a reader. Do not report pure style preferences.

Record each finding as a row in a table with these columns:
| ID | Location (problem and part) | Type | Severity | Issue | Proposed fix | Affects solutions? | Confidence |

Types: Error (false statement or wrong solution), Gap (a missing hypothesis, or background the book never supplies), Guidance (a guided step that does not lead anywhere or misleads), Cross-reference, Calibration (stars or label), Exposition (unclear enough to mislead).
Severity: High (a reader would be stuck or misled), Medium, Low.
Confidence: certain, likely, or worth a second look. Give a short argument or counterexample for every Error.

Rules:
- Do not renumber anything, and do not propose new numbered problems: the topology and analysis books cite these numbers. If something missing should be added, propose it as a new lettered part or list it under "Suggestions".
- Prefer the smallest fix that makes a problem correct and still well guided.
- Avoid false positives. If you are unsure, mark the item "worth a second look" and explain why.

End with three short sections: "Summary" (counts by type and severity; your overall judgment of the chunk), "Suggestions" (optional improvements, not errors), and "Things done well" (so the fixer does not "fix" them).

Return one file: Category-Theory-Through-Problems-Review-R?-v3.md
```

**Expect back:** `Category-Theory-Through-Problems-Review-R1-v3.md` … `-R6-v3.md`.

## Session A: apply the errata (book v4)

**Attach:**

- `Category-Theory-Through-Problems-v3.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md`
- `Category-Theory-Through-Problems-v3-Changes.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`
- all six review files, `Category-Theory-Through-Problems-Review-R1-v3.md` through `-R6-v3.md`

**Paste:**

```text
You are producing the fourth edition (v4) of *Category Theory Through Problems* by applying the findings of six independent reviewers (files R1–R6). You did not write the book.

For every finding:
1. Verify it yourself. Reviewers can be wrong. Accept, modify, or reject it, with a one-line reason.
2. For accepted findings of type Error, Gap, Guidance, Cross-reference or Calibration, fix the book with the smallest change that makes it correct and still well guided.
3. Apply Exposition fixes and Suggestions only where they clearly help a reader. List the ones you skip.

Rules: do not renumber any problem (other books cite these numbers). New material goes in as lettered parts. Keep the house style (style guide sections 3–6). Do not edit the solutions file; another agent will update it from your report.

Afterwards:
- Run every check in section 10 of the style guide (items 1–3 and 5–7; item 4 is the solutions agent's).
- Build the book and workbook PDFs with the pipeline in section 9 of the style guide, with date "Fourth edition, December 2026" (or the current month).
- Render and look at sample pages, including every page you changed.

Return:
- Category-Theory-Through-Problems-v4.md, .pdf, and Category-Theory-Through-Problems-Workbook-v4.pdf
- Category-Theory-Through-Problems-v4-Changes.md: a table of every finding (ID, decision, what changed), plus a section "Solutions affected" listing every solutions entry that must change and why
```

## Session B: update the solutions (solutions v4)

**Attach:**

- `Category-Theory-Through-Problems-v4.md`
- `Category-Theory-Through-Problems-Hints-and-Solutions-v2.md`
- `Category-Theory-Through-Problems-v3-Changes.md`
- `Category-Theory-Through-Problems-v4-Changes.md`
- `Category-Theory-Through-Problems-Style-Guide-v3.md`

**Paste:**

```text
You are bringing the hints-and-solutions companion of *Category Theory Through Problems* up to the fourth edition of the book.

Tasks:
1. Write the entries still missing from v3, listed in the v3 changes file: 2.9, 4.2(e), 5.1(d), 8.9, 10.8(e), 11.8, 12.23(d).
2. Update every entry listed under "Solutions affected" in the v4 changes file, so that each solution proves the statement as it now reads.
3. Add entries for any new lettered parts introduced in v4 that the coverage rule requires: every ★★/★★★ problem, Two proofs problem and prerequisite problem.
4. Update the opening of the file: the concordance note ("v3 and v4: no renumbering") and the lists of what is new.

Format: section 7 of the style guide (Hint, then Solution; Two proofs entries get Proof (a), Proof (b) and Comparison).

Work every problem you write about. If you find something wrong in the book itself, do not hide it: list it in a short errata file. Then run style guide check 4 (every required entry exists, and none refers to a nonexistent problem), and build the solutions PDF with the pipeline in section 9.

Return: Category-Theory-Through-Problems-Hints-and-Solutions-v4.md and .pdf, and (if needed) Category-Theory-Through-Problems-v4-Errata-from-Solutions.md
```

## Session C (optional): final consistency check

Run this only if session B reported errata, or if you want a last look.

**Attach:** `Category-Theory-Through-Problems-v4.md`, `Category-Theory-Through-Problems-Hints-and-Solutions-v4.md`, `Category-Theory-Through-Problems-v4-Changes.md`, the errata file from B (if any), and the style guide.

**Paste:**

```text
Check that book v4 and solutions v4 of *Category Theory Through Problems* agree. Apply any errata reported by the solutions agent to both files, without renumbering. Run all the checks in section 10 of the style guide. Spot-check ten problems chosen across the book, including at least two Two proofs problems and one from 12I: statement, guidance, and solution. Rebuild the PDFs if anything changed. Return the updated files (if any) and a short report.
```
