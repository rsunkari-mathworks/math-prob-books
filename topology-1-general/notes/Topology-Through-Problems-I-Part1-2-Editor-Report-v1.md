# *Topology Through Problems I*: editor's report on Parts I–II (v1)

*Session I-3 (editor, toolkit and Chapters 1–10), 2026-12-08. The companion to* `parts/Topology-Through-Problems-I-Part1-2-v1.md`*. It records what changed and why, the checks run, and the concerns that remain. The full registers are in the ledger; the first exports table is* `Topology-I-Exports-v1.md`*.*

## 1. Summary

- The two drafts (`Ch01-03-v1.md` by I-1, `Ch04-10-v1.md` by I-2) were merged in order into one part file: toolkit, Chapters 1–10, 76 numbered problems, 3 toolkit problems, 10 exits, 1,169 lines.
- **No problem, exit or anchor was renumbered.** The ledger's concordance has a single "no change" row.
- **One mathematical fix** (10.5(c), recorded in the errata log and the changes log). Every other statement was checked and its guided steps work (section 4).
- Exports **E11 = 9.3**, **E12 = 2.1(b), 2.1(d), 6.7(a)**, **E13 = 3.3(a), 3.2(c)** are confirmed. With the complete *Nets and Filters* map, they are published in `Topology-I-Exports-v1.md`.
- The edits are deliberately light. Both drafts were already in the house format, and the author wants Part II to keep the *Nets and Filters* voice.

## 2. Changes made to the text

| Where | Change | Why |
|---|---|---|
| T3 Checkpoint; Ch. 1 Core path; 1.6(c); Ch. 2 Core path (two places); 2.1(e); Ch. 3 Core path (two bullets); Bridge before 3.6; 3.6(f); Exit 3(b) | Plain-text problem numbers that point into Part I or Part II became live links (for example "(Problems 4.6 and 7.8)" → links to `problem-4-6`, `problem-7-8`) | I-1 left them unlinked because the targets were in another file. Now they are in the same file. References to Part III (11.x–16.x) and to the CT book stay plain text. |
| Ch. 2 Definitions | Added: an embedding is a *closed* (or *open*) *embedding* if its image is closed (or open) | 2.5(a) asks for a "closed embedding" and 3.9 relies on it; the term was never defined |
| 9B Definitions | Added: a *dense embedding* is an embedding with dense image | 9.6(c) uses the term |
| Ch. 8 Core path | The "**Two proofs:**" bullet now begins "none labeled in this chapter", then names 8.2(c) and 8.6(c) | 8.2 is not a Two proofs problem. The wording now matches the "none in this chapter" bullets of Chapters 1–7 and 10. |
| 2.4(c) | "(Compare CT 8.8(c), which uses the same set.)" → "… the same construction." | I-1's notes say that the coordinates are in the other order from CT 8.8(c), so "the same set" was not literally true |
| **10.5(c)** | "no topology … whose convergent sequences are exactly the almost-everywhere convergent ones" → "no topology … in which a sequence converges to $f$ exactly when it converges to $f$ almost everywhere" | **Erratum.** The old wording does not say that the limits agree. The guided proof applies 10.5(a) with the limit $0$, so it needs the topology's limits to be the a.e. limits. With "same convergent sequences, limits unspecified" the given route does not work. This is the only change to *Nets and Filters* wording; the intended theorem is unchanged. |

Nothing else in the book text changed. In particular, no *Nets and Filters* sentence was rewritten for style.

## 3. Uniformity: voice, depth, stars, Core proof paths

**Voice.** Part I (I-1) and Part II (I-2) use the same problem shape: headers, lettered bullet parts, guided steps, *(Choice: …)* tags, Bridges, Checkpoints and Exits. Part II keeps the *Nets and Filters* voice: the *Question.* openers of Chapters 4–5, short imperative statements, the Checkpoints with their dictionary prompts, the five senses and the three-proofs table. **Assessment: Part II still reads as *Nets and Filters*.** The additions that change its feel most are these:
- the choice tags on parts that NF did not tag;
- the guided parts added to problems that had none in NF (4.2, 4.3, 6.4, 7.4, 10.2);
- the Core proof path bullets.

All three are required by the outline and the house format, and every NF sentence is kept. I made no further changes to Part II's wording, apart from the 10.5(c) erratum. (I did not have the NF source among my inputs. This judgement rests on the text, I-2's conversion notes and the ledger's change list.)

**Depth.** Part I problems are longer and more heavily guided than Part II problems: compare 3.6 with 7.8, for example. The outline expects this, because Part I is new writing and Part II is a preserved book. I did not pad Part II or trim Part I.

**Stars.** Part II's stars follow the outline's table exactly. Part I's stars follow the outline. I found no calibration conflict across the part: comparable tasks get comparable stars, for example 2.2 ★ and 6.6 ★★, and 3.5 ★★ and 7.5 ★★. Exits come in two shapes. Part I's exits are multi-part problems at ★★, and Part II's are one-line exits at ★, as outline §5 asks ("add a one-line Exit"). The stars match the work asked. I kept both shapes and left the question to the author.

**Core proof paths.** The paragraph "Core proof path for Part II" in "Why nets and filters" lists exactly the outline's set. The Core proof path bullets of Chapters 4–10 list exactly the same problems, chapter by chapter. Every problem on these paths is labeled Core. Every chapter has a "**Two proofs:**", "**Three proofs:**" or "**Four proofs:**" bullet. In Part I every Core problem is on its chapter's path. In Part II, six Core-labeled problems (4.1, 5.1, 6.4, 6.5, 7.2, 8.4) are not on the outline's path. I kept the outline's path and raised the question.

**Duplicated material.** I checked the recall-and-compare pairs: 3.4 with 7.7 and 7.9; 3.5 with 7.5, 7.10, 9.1 and Exit 8; 1.6(c) with 6.5(c); Exit 3(b) with 4.5; 2.1(b) and 2.2(c) with 6.7; 2.2(d) with 6.6(d); 1.3(c) with 2.3(a). Each later occurrence is phrased as "recall" or "compare" with a link, so I removed nothing. Exit 1(c) overlaps 1.4(d), but it adds the homeomorphism question and points back to 1.4(d), so I kept it.

## 4. Mathematical check (statement true? guided steps work?)

Every problem, prerequisite-style part, Bridge, Worked example and Exit in the toolkit and Chapters 1–10 was checked at this level. Results:

- **Fixed:** 10.5(c), as above.
- **Checked and correct:** see the full list below. These had traps worth noting for the solutions agents, all already recorded in the I-1 and I-2 notes:
  - 2.4(c), the Challenge part: the set $W$ is open and saturated, and its image contains no basic neighborhood; the coordinate order is $(y,x)$;
  - the Bridge before 3.6: $\tfrac13$ is the best Lebesgue number, and $\min f=\tfrac16$ is attained at $\tfrac12$;
  - 3.6(c): the choice-free route works;
  - 3.7(c): the injectivity argument for the Sorgenfrey line;
  - 3.8(d): the radius $\varepsilon<\tfrac12\min(|x-y|,|x+y|)$;
  - 3.9(d): the cell structure of $\mathbb{RP}^n$;
  - 3.9(e): $[0,1]/(0,1)$ is not Hausdorff;
  - 6.3(e): a sequence whose tail filter refines $\mathcal N^*_E(a)$ is only eventually in $E\setminus\{a\}$;
  - 7.3(e): "same subnets up to tail filters" needs a Willard realization; the variant in I-2's notes works;
  - 7.6: $\infty\in\pi_X(\overline\Delta)$ gives a cluster point;
  - 7.8(e) and 7.10(b): the least or infimum point is a cluster point;
  - 9.5: Kelley's spaces $Y_i$, with $\star_i=X_i\notin X_i$ by foundation;
  - 9.8(b): the three conditions characterize ultrafilters;
  - 10.4: a topological convergence has a unique topology.
- **Verified true as stated, with steps that work:** T1–T3; 1.1–1.6, Exit 1; 2.1–2.5, Exit 2; 3.1–3.9, Exit 3; 4.1–4.7; 5.1–5.5; 6.1–6.7 and the Ch. 6 worked example (pushforwards along the sign function); 7.1–7.10 and the Bridge before 7.3; 8.1–8.8 and the Bridge before 8.6; 9.1–9.11; 10.1–10.4, 10.5(a)–(b), 10.6–10.8; Exits 4–10.

No hypothesis was found missing and no statement too weak for its exports.

## 5. Cross-references and forward promises

- **Links:** 452 internal links and 105 anchors, with no duplicates; every link resolves. For every link whose text has the form `C.N`, the link text matches its target `problem-C-N`, and every `Tn` matches `toolkit-tn`.
- **Content of references:** I checked each by hand against its target, for example: 4.3(b) → 1.3(a)(iv); 9.9(b) → 3.4(b), the $O\subseteq\overline O\subseteq V$ lemma; 9B → 1.1(a), the basis criterion; 3.8 → 2.3(b) and 3.4(c); 2.2(c) → 1.6(d); 6.7(d) → 2.1(b) and 2.2(c); 7.4(c) → 5.4, 7.1(a) and 7.2; the three-proofs table rows. All are correct.
- **Ledger forward promises:** every promise whose target lies in Parts I–II is delivered and now linked. I added rows for promises that the ledger did not list: 1.3(b) → 3.8(a); the pasting lemma → 2.3(a), 3.2, 2.5(c); the Bridge → 3.6(a); the Ch. 4, 6 and 8 Core-path claims; and Exits 4–9. Promises into Part III stay open and in plain text: 2.4(c) → 14.3(c); 3.7(c) → 11.2(d), 11.3, 12.2; 3.8(d) and 3.9(e) → 11.8(b); 9.3 used in 12.4, 14.5, 15.2; Ch. 9 → 15.2–15.3; Ch. 10 and Exit 10 → Chapter 16. Three promises point to other files:
  - the completed dictionary and the hints point to the Hints and Solutions file;
  - "the complete old-to-new map is in the introduction" points to final assembly. The map is already in the exports file.

## 6. Exports (confirmed)

| Export | Confirmed problem number | Bold statement in the text |
|---|---|---|
| E11 Tychonoff | **9.3** (full set 9.1–9.4) | 9.3 lead, tagged *(Export E11.)* |
| E12 Initial topologies | **2.1(b)** (universal property), **2.1(d)** (subspace and product), **6.7(a)** (filters and nets); supporting 2.1(a), (c), (e) | 2.1(b), 2.1(d), 6.7(a) |
| E13 Connectedness | **3.3(a)** (normed spaces, stronger than required), **3.2(c)** | 3.3(a), 3.2(c) |

Each export is proved exactly as the requirements file states it, or in a stronger form. The hypotheses actually used are in `Topology-I-Exports-v1.md`.

## 7. Style guide §10 checks on the merged part

1. **Anchors and links:** 105 anchors, no duplicates; all 452 links resolve.
2. **Numbering:**
   - Chapter 1: 1.1–1.6.
   - Chapter 2: 2.1–2.5.
   - Chapter 3: 3.1–3.9.
   - Chapter 4: 4.1–4.7.
   - Chapter 5: 5.1–5.5.
   - Chapter 6: 6.1–6.7.
   - Chapter 7: 7.1–7.10.
   - Chapter 8: 8.1–8.8.
   - Chapter 9: 9.1–9.11.
   - Chapter 10: 10.1–10.8.

   Each chapter is consecutive, and every `problem-C-N` anchor sits directly above its matching header.
3. **Stars:** every problem, toolkit problem and exit header (89 in all) carries a star rating.
4. **Solutions coverage:** every ★★ and ★★★ problem, every Three or Four proofs problem, T3 and the ★★ exits are on the solutions-needed lists, in the I-1 and I-2 notes. **Change for the solutions agent:** 10.5(c) is reworded, so the solution must use the hypothesis on limits. There are no prerequisite problems in Parts I–II.
5. **No unproved inputs:** the only Theorem (cited) entries are Zorn's lemma and the well-ordering theorem, both in the outline's table. There is no "as an input" phrasing. No "simply" or "easy to see" appears. "Clearly" appears once, in the question in 10.7(b), which is NF text; I kept it and raised it with the author.
6. **Old numbers:** no NF numbers appear in the book text. The only remaining plain-text problem numbers point to Part III (11.2, 11.3, 11.8, 12.2, 14.3, 15.3) or to the CT book (2.9, 4.2, 8.8).
7. **PDF rendering:** I built a test PDF of the part with pandoc and XeLaTeX (report class, anchors converted to spans, 43 pages) and looked at sample pages, including the Chapter 1 opening and a Chapter 9 page. Headers, bullets, stars and mathematics render. The full book and workbook build belongs to final assembly.

## 8. Remaining concerns (also in ledger §12)

1. **Format of defined terms.** Part I's Definitions paragraphs use *italics*; Part II's use **bold** (the NF style), and Part I uses bold for some terms defined inside problems. I left this alone; the author should choose.
2. **Exit shapes.** Part I's exits are multi-part (★★); Part II's are one line (★). I kept both.
3. **Core problems missing from Part II's Core proof paths:** 4.1, 5.1, 6.4, 6.5, 7.2 and 8.4. Add them to the paths, or relabel them?
4. **Running example "Hilbert cube: product convergence (6.6)"** (outline §4). Problem 6.6 does not mention the Hilbert cube. The introduction will have to trace this example elsewhere, or a sentence will have to be added to 6.6(b).
5. **"Clearly" in 10.7(b)**, which is NF text.
6. **Open questions already in the ledger:**
   - 2.4(c) as a Challenge part;
   - whether $\varnothing$ is connected;
   - Part headings;
   - the extra choice tags;
   - the 10A heading;
   - the short course and 6.7;
   - where "Why nets and filters" is placed.

   I left all of these to the author and to final assembly. My recommendations are in the ledger answers where I had one.
7. **File name.** The requirements file asks for `Topology-Exports-v1.md`. The outline, written after the split into two volumes, names `Topology-I-Exports-v1.md`. I followed the outline and said so in the file's preamble.
8. **Outline erratum.** The outline's example "0.2(d) → 3.4(d)" should read 3.4(b). The ledger errata log and the exports map record this; the outline file itself is not mine to edit.
