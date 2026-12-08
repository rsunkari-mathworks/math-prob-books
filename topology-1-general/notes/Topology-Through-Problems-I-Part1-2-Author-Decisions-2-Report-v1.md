# *Topology Through Problems I*: the author's answers to the errata pass's open questions, applied (v1)

*Second author-decisions session for Parts I–II, 2026-12-08. It applies the author's answers to the three questions left open by the errata pass on Parts I–II. It records what changed and where, and the checks run. The ledger has the full record: the answers in §12, the change rows in §9, and the new conventions in §0.*

## 1. Summary

| Question | Author's answer (verbatim) | Decision |
|---|---|---|
| Q1. Should every lead that gets an ultrafilter from 8.3 carry a choice tag? | "We don't need to add Choice tag unless you think it helps." | **No new tags.** The existing tag on 8.8's lead **stays**, because it helps. It tells the reader that only the existence of $\mathcal U$ uses choice (Zorn, through 8.3(b)), and that (a)–(d) are choice-free once $\mathcal U$ is given. The proof ledger of 10.7 needs exactly that. 8.7(b), the nonprincipal points of 9B and the Bridge before 8.6 stay untagged. |
| Q2. Should 11.8(b) be written as "a second proof, through normality"? | "Multiple expositions of the same thing is very instructive!" | **Yes.** In outline §5, 11.8(b) now asks for a second proof through normality, with a short comparison to the direct proof in 3.9(e). It no longer says "completing 3.9(d)". The part file's pointer in 3.9(e) now mentions the comparison. |
| Q3. 5.5 seems light for ★★★. | "Adjust the rating if it's not complex." | **Lowered to ★★.** Parts (a) and (b) follow at once from 5.4, and (c) needs one idea. By the style guide's §4, that is "needs one real idea", which is ★★. |

- **No renumbering.** No problem, part, exit or anchor moved.
- **No export statement changed.** The session did not touch E11 (9.3), E12 (2.1(b), 2.1(d), 6.7(a)) or E13 (3.2(c), 3.3(a)), so the exports file was not edited.

## 2. Mathematics checked

- **5.5.**
  - (a) The index set of 5.4 consists of pairs $(B,b)$ with $B\subseteq X$ and $b\in X$, so it is a subset of $\mathcal P(X)\times X$. This is a one-line check.
  - (b) This is 5.4(d) restated, with the remark that each class is a proper class.
  - (c) The constant net indexed by $\{T\}$, with the indiscrete preorder, exists for every set $T$ when $X\ne\varnothing$. So the union of the domains of a set of all nets would contain every set, which gives Russell's paradox.

  That is one real idea and no multi-step argument, so the problem is ★★. The style guide asks for a Bridge only before ★★★ Core problems. 5.5 is an Extension problem with no Bridge before it, so no Bridge question arises.
- **11.8(b) as a second proof.** The brief for the Chapter 11 drafter was checked. Suppose $X^{k-1}$ is compact Hausdorff, and let $Y=X^{k-1}\sqcup\bigsqcup_jD^k$. The relation on $Y$ that attaches the cells is the union of three pieces:
  - the diagonal;
  - the graph of $\varphi$ and its transpose;
  - $(\varphi\times\varphi)^{-1}(\Delta)$ on the attaching spheres.

  Each piece is closed in $Y\times Y$, because $X^{k-1}$ is Hausdorff and the spheres are closed. So 11.8(a) applies at each step of the induction on skeleta.

  The comparison the drafter is asked to make: the direct proof of 3.9(e) uses only the Hausdorff property of the previous skeleton and the radial geometry of the disk, and it works for cells attached to any Hausdorff space. The normality proof needs compactness, both for normality and for the closed quotient map, but it uses no geometry and works for every closed equivalence relation.
- **8.8 tag.** Given $\mathcal U$, part (a) uses 8.5(a), which is choice-free, and parts (b)–(d) make no choices. Part (e) carries its own Zorn tag.

## 3. Changes, file by file

**`parts/Topology-Through-Problems-I-Part1-2-v1.md`** (edited in place):
- 5.5 header: ★★★ → ★★.
- 3.9(e), last sentence: "(Problem 11.8(b) gives a second proof, through normality, and compares the two.)" It previously ended "…through normality.)".
- Nothing else changed. In particular:
  - The 8.8 lead tag is unchanged.
  - 3.8(d)'s pointer ("gives a second proof that $\mathbb{RP}^n$ is Hausdorff") already agrees with the new brief.
  - The Chapter 3 Core path bullet for 3.9 already says "compact and Hausdorff".
  - 5.5 stays on the "How to work" skip list and on the short course's omission list. It is still an Extension problem, and neither list is a list of ★★★ problems.

**`Topology-Through-Problems-I-General-Topology-Outline-v2.md`:**
- §5, NF star table: NF 2.5 (= 5.5) is now ★★, with a pointer to §11 item 7.
- §5, Chapter 3: 3.9(d), "Hausdorff (forward reference to 11.8)", now notes that the book's 3.9(e) proves this directly and that 11.8(b) is a second proof.
- §5, Chapter 11: 11.8(b) is rewritten as **a second proof, through normality**. It gives the induction with a closed attaching relation, ends with a short comparison with 3.9(e), and tells the drafter not to present (b) as completing 3.9.
- §11: new item 7 records the three decisions.

**`Topology-Through-Problems-I-Ledger-v1.md`:**
- Header (last updated by).
- §0: two new settled conventions:
  - choice tags on assumed objects: no new lead tags, and the 8.8 tag is kept, with the reason;
  - multiple expositions are welcome: reproofs are written as second proofs and compared.
- §2: row 5.5 (★★, with the reason); row 8.8 (the tag is kept); row 11.8 (a one-line statement for the drafter).
- §7: both 11.8(b) forward-reference rows now say "author confirmed".
- §8: the choice-log row for 8.8 records the confirmed convention.
- §9: four change rows ("Author decisions 2").
- §11: the S2 nil-return row notes the later rating change.
- §12: both open questions from the errata pass are marked **Resolved** with the author's answers. A third, resolved row records the 5.5 rating question.
- §13: the exports-file note for I-10/I-19 gains item (v). The general rule "★★★ for every NF-★ problem" in `Topology-I-Exports-v1.md` needs the exception "except 5.5".

**Solutions files:** no change.
- S2's entry for 5.5 does not mention its rating. The coverage rule still requires an entry for a ★★ problem, and the existing entry still meets it.
- S3's closing remark on 8.8 already describes the lead tag as it stands.
- S2's errata file (`solutions/Topology-Through-Problems-I-Errata-S2-v1.md`), which is not an output of this session, still calls 5.5 "★★★ … light for three stars". That remark is now historical: it is the observation that led to the change.

## 4. Checks (style guide §10, part file)

1. `python3 shared/check.py`: 105 anchors, no duplicates, no broken links. All 503 `](#…)` links resolve. Every link of the form `[C.N](#problem-C-N)` matches its target.
2. Numbering: Chapters 1–10 have 6, 5, 9, 7, 5, 7, 10, 8, 11 and 8 problems, numbered consecutively. All 76 `problem-C-N` anchors match their headers.
3. Every one of the 89 problem, toolkit and exit headers has a star rating. One rating changed (5.5).
4. Solutions coverage: 5.5 (now ★★) keeps its S2 entry. No problem was added or removed, and no statement changed.
5. No "as an input" phrasing, and no new Theorem (cited). The only occurrences of "simply", "clearly" or "it is easy to see" are the two uses of "clearly" kept in 10.7(b) by the author's earlier decision.
6. Nothing was renumbered, so there are no stale numbers.
7. Rendering: the edits are a star in one header and a clause in one sentence, so the PDF was not rebuilt. The layout checks are left to final assembly.

## 5. For later sessions

- **I-4 (Chapter 11):** follow outline §5 for 11.8(b) and ledger §0 ("multiple expositions"). 3.9(e) and 3.8(d) already point to 11.8(b) as a second proof, and 3.9(e) promises a comparison.
- **I-10 or I-19:** add the 5.5 exception to the star rule in `Topology-I-Exports-v1.md` (ledger §13, item (v)).
- **Later parts:** add a choice tag to a lead only where it tells the reader something, as 8.8's does (ledger §0).
