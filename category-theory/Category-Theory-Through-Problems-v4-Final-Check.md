# *Category Theory Through Problems* (v4): final consistency check

Inputs: `Category-Theory-Through-Problems-v4.md` (book), `Category-Theory-Through-Problems-Hints-and-Solutions-v4.md` (solutions), the v4 changes file, the errata file from the solutions agent, and style guide v3. I read both v4 files in full.

## Changes made

| File | Where | Change |
|---|---|---|
| Book | Field prerequisite (`prep-fields`), part (b) | Erratum applied: "in a principal ideal domain, for $m\ne0$, $(m)$ is maximal iff $m$ is irreducible". No renumbering; no anchor changed. |
| Solutions | "Fields" entry, (b) | The edge-case parenthesis now refers to the hypothesis in the statement: "(The hypothesis $m\ne0$ in the statement is needed: in a field $(0)$ is maximal but $0$ is not irreducible. Only $m\ne0$ is used below.)" |
| Solutions | "Urysohn" entry | Added the *Outline:* label. The prerequisite is a Challenge, and every other Challenge entry carries that label, as "How to use this file" says. The content is unchanged. |

That was the only erratum reported. I found no other disagreement between the book and the solutions. Every solutions entry that the v4 changes file marked as changed or missing follows the v4 statement. Among them: 1.15, 2.8 (the convention, $\bar\alpha\alpha\simeq c_{\alpha(0)}$, and the unit laws), 3.2(d) ($(1\downarrow P)^{op}$), 7.6(c),(d), 8.1(e) (the new rank), 8.4(d), 8.7(b) (the units coincide), 8.9(d), 10.8(b),(e), 11.6, 11.7, 12.6, 12.15, 12.20(c), 12.22, 12.24 (left $\pi_1$-sets), 12.25(a), the Poincaré prerequisite (b), 12.26(c), 12.30(e) (which has no anchor link), and 12.31(c).

## Section 10 checks

1. **Links and anchors:** 208 anchors, no duplicates, no broken links (`shared/check.py`). The solutions file contains no `](#` links.
2. **Numbering:** problem numbers are consecutive in every chapter (19, 9, 10, 10, 10, 8, 7, 9, 8, 9, 8, 31; 138 in total), and each `problem-C-N` anchor matches its header.
3. **Stars:** all 180 problem headers have a star rating (2 toolkit, 138 numbered, 40 prerequisite).
4. **Coverage:** all 126 ★★/★★★ and Two proofs problems have a solutions entry. All 40 prerequisite problems and T1–T2 have entries too. No entry refers to a nonexistent problem. A script checked every `N.M` and `N.M(x)` reference in both files against the book's problems and their lettered parts, and none is dangling.
5. **No "as an input" phrasing:** the grep finds nothing in either file. Every unproved result is a **Theorem (cited)** with a row in the Cited theorems table (ten rows; the fundamental theorem of algebra has its row).
6. **Renumbering:** nothing was renumbered in v4. The reference check in item 4 covers both files.
7. **Rendered pages:** I rendered and inspected these pages:
   - book p. 14 (Chapter 1 opening with Core proof path);
   - book pp. 16–17 (the end of 1A, then 1B starting on a fresh page);
   - book p. 38 (the corrected field prerequisite);
   - book p. 78 (12I opening, bump and IFT prerequisites);
   - workbook p. 99 (field prerequisite on its own page, with the *Work* rule);
   - solutions p. 4 (the amended Fields entry).

   Headers, lists, math and stars render correctly, and chapters and sub-topics start at the top of a page.

## Spot checks (statement, guidance, solution)

| # | Problem | Verdict |
|---|---|---|
| 1 | 1.15 balance in preorders | Correct. The statement, the guidance and the solution agree; the Comparison covers 1.13 and 1.14. |
| 2 | 2.8 paths and homotopy | Correct. I verified the associativity reparametrization $\phi$ ($t/2$, $t-\frac14$, $2t-1$) piece by piece, and checked both unit-law $\phi$'s and $\bar\alpha\alpha\simeq c_{\alpha(0)}$ under the book's convention. |
| 3 | 3.10 **Two proofs:** Cantor and Lawvere | Correct. The fixed point $\phi\langle a,a\rangle$ checks out with $!\circ a=1_1$. The identifications of $D$ and $t$ in the Russell and halting comparisons are consistent. |
| 4 | 5.8 **Two proofs:** fundamental theorem of Galois theory | Correct. In (a) the bound $\lvert\operatorname{Gal}\operatorname{Fix}H\rvert\le[L:L^H]$ uses Artin (d). For (c), surjectivity onto $\operatorname{Aut}(E/K)$ follows by extending through the Galois prerequisite (c) with $\tau f=f$, and the order count $[E:K]$ holds. |
| 5 | 7.6 probability monad | Correct. The algebra-law computation gives $\nu=\mu(1-\lambda)/(1-\lambda\mu)$, with $(1-\lambda\mu)(1-\nu)=1-\mu$. The join-semilattice argument in (d) is sound. |
| 6 | 8.1(e) coherence for associators | Correct. $r((XY)Z)-r(X(YZ))=\lvert X\rvert$, and $r\ge0$. The diamond cases (disjoint, nested, pentagon) are exhaustive, and the inverse step telescopes. |
| 7 | 10.8 group cohomology and the bar resolution | Correct. The freeness basis, the cocycle identity at $(1,g,gh)$ and the coboundaries $gv-v$ all check. In (e), $a\to b\mapsto b^{-1}a$ is a functor $EG\to BG$, and the quotient formula matches the book. |
| 8 | 12.20 **Two proofs:** Pontryagin duality | Correct. In (c), $\psi=\psi^2\circ f=\psi^4$ on $C_5$ forces $\psi^3=1$, hence $\psi=1$, which is a contradiction. The Comparison matches the v4 statement. |
| 9 | 12.23 **Two proofs:** $\pi_1(S^1)\cong\mathbb Z$, with Brouwer (d) | Correct. The vertex group is free on $v^{-1}u$. For (d), the quadratic $at^2+2bt+c$ with $c\le0$ makes the larger root $\ge0$ and continuous, and $t=0$ on $S^1$ because $b\ge0$. |
| 10 | 12.31 **Two proofs:** $H^1_{dR}(S^1)\cong\mathbb R$ (12I) | Correct. The map $(a,b)\mapsto(a-b,a-b)$ follows the sign convention of 12.30(c). The connecting map gives $d\rho_V$ supported in $W_1$ with integral $\pm1$. The period construction in (c) is well defined and homotopy invariant. I also checked 12.30(e)(i)–(iii) along the way: the long exact sequence gives $\check H^1(\mathcal Z^q)\cong H^{q+1}_{dR}$ and the shift for $p\ge2$. |

All ten verdicts: **correct**, with no further changes needed.

## PDFs rebuilt

All three were rebuilt with `shared/build.py` (book, workbook), the section 9 preprocessing for the solutions, and pandoc 3.1/XeLaTeX with `shared/header.tex`, dated "Fourth edition, December 2026":
- `Category-Theory-Through-Problems-v4.pdf`: 90 pages.
- `Category-Theory-Through-Problems-Workbook-v4.pdf`: 249 pages.
- `Category-Theory-Through-Problems-Hints-and-Solutions-v4.pdf`: 37 pages (article class, `--shift-heading-level-by=-1`, table of contents).

## Left for the style-guide maintainer (not changed here)

The housekeeping items listed at the end of the v4 changes file are still open in `shared/Category-Theory-Through-Problems-Style-Guide-v3.md`:
- §1 should say 17 Two proofs problems, and its sentence about the snake lemma should match the v4 introduction.
- §3 should say five running examples.
- The §12 contents list has stale labels and stars.
