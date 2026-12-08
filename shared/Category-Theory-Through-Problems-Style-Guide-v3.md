# *Category Theory Through Problems* (v4): Description, Style Guide, and Handoff Notes

*For anyone (human or agent) writing a companion book in the same series, such as the geometry and topology books. It records what the book is, how it is organized, every convention and label agreed for it, the format of the companion files, and how the PDFs were built and checked. The file name keeps its `-v3` tag; the facts about the book reflect book v4 (December 2026).*

---

## 1. What the book is

**Title:** *Category Theory Through Problems*. **Subtitle:** *A problem book for advanced undergraduates and beginning graduate students*. **Edition:** Fourth edition (v4), December 2026. v3 added an algebraic-topology thread (2.9, 8.9, 11.8 and new parts 4.2(e), 5.1(d), 10.8(e), 12.23(d)). v4 applies six independent reviews: added guidance inside existing parts, one Background paragraph before 2.8 (anchor `prep-pasting`), part (e) of the 12D prerequisite on the sheaf property on basic opens, and some label and star changes (see §12). Neither edition renumbered any existing problem.

**Thesis.** Category theory is taught as a way to solve mathematical problems, and the book's central claim is that **categorical arguments are already present throughout mathematics**. The reader proves the categorical results as a single proof sequence while several areas of mathematics develop in parallel (representation theory, commutative algebra, Galois theory, order and logic, topology, analysis and probability, combinatorics, homological algebra, algebraic topology, sheaves and affine geometry, smooth manifolds).

**Signature device: Two proofs.** A familiar theorem is proved (a) traditionally, (b) categorically, then (c) compared: which hypotheses each proof used, which one transfers, and what each hides. Some comparisons (Maschke's theorem in the Two proofs problem 6.4, and the discussion of the snake lemma in 6.6(d), a Core problem) are deliberately cases where the traditional argument is shorter. Honesty about where categorical language does *not* help is part of the style.

**Audience and background.** Advanced undergraduates and beginning graduate students. Assumed: proof-writing, sets and functions, elementary linear algebra (and, for 12I only, undergraduate multivariable calculus). **Everything else is built as prerequisite problems**, assuming the reader may never have seen the topic or may have forgotten it.

**Sources of scope** (problem formulations are original): Leinster, *Basic Category Theory*; Riehl, *Category Theory in Context*; Mac Lane, *Categories for the Working Mathematician*. Capstone 12I follows the rigor of Warner, *Foundations of Differentiable Manifolds and Lie Groups*.

**Size.** 2 toolkit problems, 138 numbered problems, 40 prerequisite problems (8 of them marked Challenge, plus Challenge parts inside other problems), 17 Two proofs problems, 11 exit problems. PDF lengths (v4): book 90 pages, workbook 249 pages, solutions 37 pages.

## 2. Files in the v4 set

| File | Contents |
|---|---|
| `Category-Theory-Through-Problems-v4.md` / `.pdf` | The book |
| `Category-Theory-Through-Problems-Hints-and-Solutions-v4.md` / `.pdf` | Companion: hints and condensed solutions (v4) |
| `Category-Theory-Through-Problems-Workbook-v4.pdf` | The book with every problem on its own page plus workspace |
| `Geometry-Problem-Book-Plan-v2.md` | Planning notes for the companion geometry book |
| `Category-Theory-Through-Problems-v4-Changes.md` | What v4 changed (review findings and decisions), and the solutions entries affected |
| `Category-Theory-Through-Problems-v4-Final-Check.md` | Final consistency check of the v4 book and solutions |
| `Topology-Through-Problems-I-General-Topology-Outline-v2.md`, `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md` | Outlines and drafting briefs for the two-volume topology companion |
| `Topology-Through-Problems-Agent-Prompts-v1.md`, `Category-Theory-Through-Problems-Review-Prompts-v3.md` | Paste-ready agent prompts with attachment lists |

**Naming rule:** the version tag goes at the **end** of every file name (`…-v2.md`, `…-v2.pdf`), for all file types.

## 3. Structure of the book

**Front matter, in order:** Introduction (goal; *Two proofs of the same theorem* with a miniature example on page one; structure and labels; difficulty scale; where hints live; roadmap by part; five running examples; strand table; prerequisite index), How to use this book (starting background, conventions), Reading routes, Contents.

**Body:** Opening toolkit (T1, T2), Chapters 1–11, Chapter 12 (capstones 12A–12I).

**Back matter:** Cited theorems (table), Pattern atlas (table), Notation index (table), Further reading.

**Every chapter has the same skeleton:**

1. `## Core proof path`: a linked bullet list of the problems on the main proof sequence, each with one sentence on what it proves and what later depends on it, plus, if the chapter has any Two proofs problems, a **Two proofs:** bullet naming them.
2. **Definitions** paragraph (bold run-in head), then a **Worked example** paragraph where useful.
3. Problems, interleaved with **Prerequisite problems**, **Background** paragraphs, and **Bridge** paragraphs. A bridge is an unnumbered warm-up that isolates the one idea the next problem needs.
4. Occasional **Checkpoint** or **Reading gate** paragraphs.
5. **Exit** problem connecting to later chapters, either as a bold run-in **Exit.** paragraph or under an `### Exit problem` heading.

**Capstones (Chapter 12)** are independent projects. Each section opens with a **Prerequisites:** line naming chapters/problems and, for outside knowledge, exactly what is assumed. Chapter 12 opens with "Core proof paths for the capstones", one bullet per section.

**Five running examples** (traced across chapters in the introduction): the characteristic-two swap ($C_2$ on $k^2$); the tensor product; induction of representations; Galois correspondences; the circle.

## 4. Labels, numbering, and difficulty

**Problem header format** (bold, on its own line, followed by a blank line, then lettered parts):

```
<a id="problem-5-8"></a>

**Problem 5.8 [Two proofs: the fundamental theorem of Galois theory] ★★★**

- **(a) Traditional.** ...
- **(b) Categorical.** ...
- **(c) Compare.** ...
```

**Label vocabulary** (inside the square brackets, followed by a short descriptive title):

| Label | Meaning |
|---|---|
| **Core** | Constructs objects or proves results later problems depend on |
| **Transfer** | Recognize the same structure in another subject, or find exactly where an analogy breaks |
| **Two proofs** | (a) Traditional, (b) Categorical, (c) Compare. Combined forms like "Two proofs and Core" are allowed |
| **Application** | Uses a just-proved result on a concrete case |
| **Extension** | Deeper result, not a prerequisite for the main sequence |
| (no label) | A plain titled problem, e.g. "[Linearization]" |

Companion books may add labels for their own signature devices and must define them in their introduction. *Topology Through Problems* (Volume I) adds **Three proofs** (traditional, nets, filters) and **Four proofs (I)–(IV)** for Tychonoff's theorem.

**Difficulty stars**, after the closing bracket: ★ direct verification; ★★ needs one real idea; ★★★ multi-step argument where a hint may be worthwhile.

**Lettered parts:** every problem is split into parts formatted as a bullet list `- **(a)** …`. Parts may carry their own tags: `*(Challenge ★★★.)*`, `*(Discussion.)*`, `*(Optional, infinite dimension.)*`, or named results such as `*(Dedekind.)*`.

**Prerequisite problems** (unnumbered, placed immediately before the first problem that needs them):

```
<a id="prep-fields"></a>

**Prerequisite problem: field extensions and degree ★★.** <definitions in prose>

- **(a)** ...
```

**Challenge prerequisites** prove genuinely hard background theorems (Urysohn, the Nullstellensatz over ℂ, the universal cover, the inverse function theorem, partitions of unity, ...). The header carries the tag, e.g. `**Prerequisite problem: the inverse function theorem (Challenge ★★★).**`. The introduction tells the reader they may use the result and return to the proof later. The solutions file gives an outline proof for each.

**Theorem (cited):** used only when a result needs more machinery than the book develops. It is written inline as `**Theorem (cited)** (Name; Author, *Title*, section): statement.` and listed in the back-matter *Cited theorems* table. **Policy agreed with the author: prove everything possible as (prerequisite) problems; cite only as a last resort.** The current cited list: Zorn's lemma (as an axiom); the fundamental theorem of algebra; the Nullstellensatz for general algebraically closed fields; Freyd–Mitchell; Mac Lane coherence with units; compactly generated spaces are cartesian closed; sheaves on a basis and scheme gluing facts; infinite Stone duality; the hairy ball theorem; de Rham's comparison theorem.

**Numbering:** problems are numbered `chapter.n` consecutively within each chapter. New problems are **inserted where they belong**, with renumbering, not appended. The solutions file carries a concordance table mapping previous to current numbers.

**Anchors:** HTML anchors `<a id="..."></a>` on their own line before each item, with a blank line after: `problem-C-N`, `prep-<slug>` (also used on some Background paragraphs, e.g. `prep-groups`, `prep-characteristic`, `prep-pasting`), `toolkit-<slug>`, `chapter-N` (`chapter-0` for the toolkit), `section-12a` … `section-12i`, `cited-theorems`, `pattern-atlas`, `notation-index`. Cross-references use `[text](#anchor)`, and every link must resolve.

## 5. Mathematical conventions

- $gf$ means $g\circ f$ (first $f$, then $g$). Path composition in $\Pi_1$ uses the same right-to-left convention.
- Categories are locally small; limits and colimits are over small diagrams unless stated. For functor categories, take a small source or an enlarged universe.
- Rings have units and ring maps preserve them; problems about commutative rings include the zero ring. Modules are left modules unless stated. Full subcategories inherit all maps.
- Set theory with choice, used as **Zorn's lemma** (stated in the opening toolkit).
- Universal properties are always proved in both directions: existence of the map and its uniqueness.
- Notation (see the book's notation index): $\mathcal C(A,B)$, $\mathcal C^{op}$, $BG$, $k[X]$, $k[G]$, $V^G$, $V_G$, $\operatorname{el}F$, $(S\downarrow T)$, $y$ for Yoneda, $\Delta$, $L\dashv R$ with $\eta,\varepsilon$, $\operatorname{Ind}/\operatorname{Res}/\operatorname{Coind}$, $T^{-1}M$, $L^H$, $\operatorname{Aut}(L/K)$, $(T,\eta,\mu)$ and $\mathcal C^T$, $\int_a$ and $\int^a$, $\operatorname{Lan}_J$, $\operatorname{Ran}_J$, $\operatorname{Spec}A$, $D(f)$, $A_{\mathfrak p}$, $\beta X$, $\widehat A$ (presheaves on $A$, hat-sets of ultrafilters, or the character group, depending on context), $\Pi_1(X)$, $\pi_1(X,x)$, $C^\infty_M$, $\mathfrak m_p$, $T_pM$, $TM$, $\Gamma(E)$, $\Omega^k$, $H^k_{dR}$.
- Math is written in LaTeX with `$...$` and `$$...$$`, using standard amsmath/amssymb commands only (`\operatorname`, `\rightrightarrows`, `\xrightarrow`, `\varprojlim`, `\dashv`, `\widehat`).

## 6. Writing style

- **Statements are guided proofs.** A problem names the construction and the key step ("use the triangles for the unit laws and naturality of the counit for associativity"), rather than just asking "prove X".
- **Bridges** before hard problems isolate the one idea needed, often as a small concrete calculation.
- **Honest transfers.** Ask where an analogy *breaks* (Top is not balanced; completion is not a reflection for continuous maps; Top is not cartesian closed).
- **Concrete test cases** accompany abstract claims ($\mathbb Z/6$ with $T=\{1,3\}$; $S_3$ and $C_2$; $\mathbb Q(\sqrt[3]2)$; $k[x]/(x^2)$; $\sin(1/x)$).
- **Cross-references** link back ("compare 12.18(b)") and forward ("Problem 9.7 gives a second proof"). The **Pattern atlas** lists every place each recurring argument occurs.
- Prose is plain and direct, with full sentences in statements and no rhetorical flourishes. Avoid "simply", "clearly" and "it is easy to see".

## 7. The companion hints-and-solutions file

- Title: *Category Theory Through Problems: Hints and Condensed Solutions*. It opens with "How to use this file", the **concordance table** (previous → current numbering), and lists of new problems and new prerequisite problems.
- **Coverage agreed:** every non-routine problem (★★ and ★★★), every Two proofs problem, and every prerequisite problem. ★ problems without an entry are routine.
- Sections: "Opening toolkit and prerequisite problems", then one `## Chapter N` per chapter (12I has its own prerequisites and problems subsections).
- **Entry format:** `**5.8 Two proofs: …**` or `**6.6.**`, followed by `*Hint:*` (read first) and `*Solution:*` (condensed, expandable to a full proof). Two proofs entries have `*Proof (a):*`, `*Proof (b):*`, `*Comparison:*`. Challenge entries give an *Outline*. Selected longer solutions are marked "(selected solution)".
- The solutions file does not use anchor links into the book (it is a separate document); it refers to problems by number.
- **Division of labor (from v3).** Solutions are written by a separate agent, not by the agent who drafts or edits the book. A drafting agent instead produces a *solutions-needed* list: every new or changed ★★/★★★ problem, Two proofs problem, and prerequisite problem, with the parts that changed.

## 8. The workbook

Same text as the book, but every problem starts on a new page: toolkit, numbered, prerequisite, Challenge, and exit problems. Each problem ends with a thin gray rule labeled *Work*, and the rest of the page is blank for working. Definitions, bridges, and background paragraphs remain between problems, so the workbook is self-contained.

## 9. PDF build pipeline (pandoc 3.1 + XeLaTeX)

Preprocessing (`build.py`):

1. Convert `<a id="x"></a>` to pandoc spans `[]{#x}`, so internal links work in the PDF.
2. Insert a blank line before any bullet list that directly follows a paragraph (pandoc needs it).
3. For the book: drop the markdown title line and manual Contents section (LaTeX makes a TOC); promote "Introduction", "How to use this book", and "Reading routes" to top level, and demote the introduction's subsections one level.
4. For the workbook: before each problem header, insert `\newpage` (moving its anchor along with it); at the end of each problem block, insert `\workspace` and `\newpage`. A block ends at the next anchor, heading, or bold run-in paragraph.
5. For solutions: drop the title line; build with `--shift-heading-level-by=-1`.
6. **Book layout: every chapter and every sub-topic starts on a new page.** Chapters (`#`) start new pages automatically in the `report` class. For the book PDF, insert a raw `\clearpage` before every `##` heading (lettered sections such as 1A, 1B; capstone sections 12A–12I; Introduction subsections). Put the break above any anchor lines that belong to the heading, so links land on the new page. **Exception:** do not insert a break when the `##` heading directly follows its chapter heading (for example "Core proof path"), so a chapter title never sits alone on a page. The workbook does not need this step, because every problem already starts its own page.

```python
# book_paged.md = book.md with a page break before each sub-topic
out = []
for l in open('book.md').read().split('\n'):
    if l.startswith('## '):
        j = len(out) - 1                      # previous real line
        while j >= 0 and (not out[j].strip() or out[j].startswith('[]{#')): j -= 1
        if j >= 0 and not out[j].startswith('# '):   # not first heading of a chapter
            k = len(out)                      # move above the heading's anchors
            while k > 0 and (not out[k-1].strip() or out[k-1].startswith('[]{#')): k -= 1
            out[k:k] = ['', '\\clearpage', '']
    out.append(l)
open('book_paged.md', 'w').write('\n'.join(out))
```

Build the book PDF from `book_paged.md`.

`header.tex` (included with `-H`):

```latex
\usepackage{newunicodechar}
\newfontfamily\starfont{DejaVu Sans}
\newunicodechar{★}{{\starfont ★}}      % Latin Modern lacks ★
\usepackage{amsmath,amssymb}
\usepackage{fancyhdr}
\pagestyle{fancy}\fancyhf{}
\fancyfoot[L]{\small\itshape \doctitleshort}
\fancyhead[R]{\small\itshape\nouppercase{\leftmark}}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\usepackage{enumitem}\setlist{itemsep=2pt,topsep=4pt}
\setlength{\parskip}{4pt}
\usepackage{xcolor}\usepackage{etoolbox}
\AtBeginEnvironment{longtable}{\small}
\newcommand{\workspace}{\par\vspace{1.2em}\noindent{\color{gray}\rule{\linewidth}{0.4pt}}\par\noindent{\small\color{gray}\textit{Work}}\par}
\providecommand{\doctitleshort}{Category Theory Through Problems}
```

Commands:

```bash
common="--pdf-engine=xelatex -H header.tex -V geometry:margin=1in -V fontsize=11pt \
  -V colorlinks=true -V linkcolor=blue -f markdown-implicit_figures+raw_tex"
pandoc book.md -o book.pdf $common -V documentclass=report --top-level-division=chapter \
  --toc --toc-depth=1 -M title="..." -M subtitle="..." -M date="<Nth> edition, <Month Year>"
pandoc workbook.md -o workbook.pdf $common -V documentclass=report --top-level-division=chapter \
  --toc --toc-depth=1 -M title="...: Workbook" -V header-includes='\def\doctitleshort{...: Workbook}'
pandoc solutions.md -o solutions.pdf $common --shift-heading-level-by=-1 -V documentclass=article \
  --toc --toc-depth=1 -V header-includes='\def\doctitleshort{Hints and Condensed Solutions}'
```

Pitfalls found: put no `\hypersetup` in the header (hyperref loads later); keep the left header free on long chapter titles, otherwise the running title and chapter name overlap; use `\def`, not `\newcommand`, for `\doctitleshort` in `header-includes`.

## 10. Checks to run after every change

1. Every `](#anchor)` link resolves to an `<a id>`, and there are no duplicate anchors.
2. Problem numbers are consecutive in each chapter, and each anchor `problem-C-N` matches its header.
3. Every problem header has a star rating.
4. Every ★★/★★★ problem, Two proofs problem, and prerequisite problem has an entry in the solutions file, or is on the solutions-needed list for the solutions agent; no entry refers to a nonexistent problem.
5. No stray "as an input" phrasing: any unproved result must be a **Theorem (cited)** and appear in the Cited theorems table.
6. Cross-references to renumbered problems are updated (grep the old numbers).
7. Render sample PDF pages and look at them: headers, lists, math, stars, and that each chapter and sub-topic begins at the top of a page (chapter opening page, then 1A, 1B on fresh pages).

## 11. Notes for the companion geometry book

Reuse sections 3–10 unchanged: labels, stars, lettered parts, prerequisite and Challenge policy, Theorem (cited) policy, Two proofs format, solutions-file format, workbook, build pipeline, checks, and `-v2`-style file naming. Differences agreed so far: foundations at Warner's level of rigor; Riemannian content after do Carmo and Lee; category theory used only where it is the natural language, with Two proofs usually "coordinates versus invariant formalism". Cross-reference capstone 12I of this book rather than repeating it, but keep the books independently readable. See `Geometry-Problem-Book-Plan-v2.md` for the outline and open decisions. The geometry book cites the topology book for singular (co)homology (the de Rham comparison), covering spaces (the Lie correspondence), degree and the hairy ball theorem, and the Euler characteristic.

**Topology companion.** The topology book is two volumes: Volume I, general topology (outline `Topology-Through-Problems-I-General-Topology-Outline-v2.md`, whose section 9 holds the standing instructions for all agents), and Volume II, algebraic topology at Hatcher's level, including Steenrod squares (`Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md`). Together they are the series' canonical home for point-set and algebraic topology. Volume I contains *Nets and Filters* as its Part II; the two volumes re-prove the topology of this book's 12B, 12E, 12F and 12H, and exports numbered results to the analysis series. This book keeps only short algebraic-topology threads (2.9, 4.2(e), 5.1(d), 8.9, 10.8(e), 11.8, 12.23(d)) and points forward to Volume II.

## 12. Full contents of the book

Problem titles show the label, title, and difficulty. Prerequisite problems appear in place.

**Opening toolkit. Composition and well-definedness**

  - Toolkit problem T1 [Factor a map through its information loss] ★
  - Toolkit problem T2 [A generated relation need not be the given relation] ★★

**Chapter 1. Categories, actions, and what maps remember**

- *1A. Categories from familiar maps, actions, and generators*
  - Problem 1.1 [Core: familiar categories] ★
  - Problem 1.2 [Linearization] ★
  - Problem 1.3 [Core: order as composition] ★
  - Problem 1.4 [Core: one object] ★
  - Problem 1.5 [Transfer: free paths] ★
- *1B. Isomorphism, orbit data, and duality*
  - Problem 1.6 [Core: uniqueness] ★
  - Prerequisite: continuity is extra structure ★
  - Problem 1.7 [Transfer: same objects, different arrows] ★★
  - Problem 1.8 [Transfer: a group action as a groupoid] ★★
  - Prerequisite: cosets measure transitivity ★
  - Problem 1.9 [Three ways to keep action data] ★★
  - Problem 1.10 [Core: duality] ★
- *1C. Cancellation depends on the available test maps*
  - Problem 1.11 [Core: the implication diagram] ★
  - Problem 1.12 [Core: test objects] ★★
  - Problem 1.13 [Transfer: topology changes the answer] ★★
  - Prerequisite: why inverting elements determines maps ★★
  - Problem 1.14 [Transfer: epimorphisms in algebra] ★★
  - Problem 1.15 [Application: one ranking of arrows fails] ★
- *1D. When a piece splits off*
  - Problem 1.16 [Core: splittings and retracts] ★★
  - Problem 1.17 [Application: projections across fields] ★★
  - Problem 1.18 [First modular example] ★
  - Problem 1.19 [Core: split versus unsplit] ★★

**Chapter 2. Functors, natural transformations, and equivalence**

  - Problem 2.1 [Core: functors on generators] ★★
  - Problem 2.2 [Transfer: quivers] ★★
  - Prerequisite: module actions and quotients ★★
  - Problem 2.3 [Core: group actions as functors and modules] ★★
  - Problem 2.4 [Core: variance and naturality] ★★
  - Problem 2.5 [Core: functor categories] ★
  - Problem 2.6 [Core: equivalence criterion] ★★★
  - Problem 2.7 [Transfer: matrices] ★★
  - Problem 2.8 [Transfer: paths and homotopy] ★★★
  - Problem 2.9 [Transfer: the homotopy category and $\pi_0$] ★★

**Chapter 3. Representability, universal problems, and Yoneda**

  - Problem 3.1 [Core: universal elements in the wild] ★★
  - Problem 3.2 [Core: category of elements] ★★
  - Prerequisite: extend on generators, then impose relations ★
  - Problem 3.3 [Core: tensor product exists] ★★
  - Problem 3.4 [Transfer: compute from the universal property] ★★
  - Problem 3.5 [Core: Yoneda] ★★
  - Problem 3.6 [Two proofs: Cayley's theorem] ★★
  - Problem 3.7 [Core: canonical comparisons] ★★
  - Problem 3.8 [Transfer: local functions] ★★
  - Prerequisite: polynomial rings and determinants ★
  - Problem 3.9 [Transfer: functors of points] ★★
  - Prerequisite: the diagonal argument ★
  - Problem 3.10 [Two proofs: Cantor's theorem and Lawvere's fixed-point theorem] ★★

**Chapter 4. Limits and colimits**

  - Problem 4.1 [Core: basic shapes] ★
  - Prerequisite: test maps through a subspace or quotient ★
  - Problem 4.2 [Transfer: topology of maps] ★★
  - Problem 4.3 [Core: constructing arbitrary small limits] ★★
  - Problem 4.4 [Core: pasting pullbacks and detecting monos] ★★
  - Problem 4.5 [Core: pointwise limits] ★★★
  - Problem 4.6 [Transfer: invariants and coinvariants] ★★
  - Prerequisite: sums and intersections of ideals ★
  - Problem 4.7 [Two proofs: the Chinese remainder theorem] ★★
  - Prerequisite: what can a basic open observe? ★
  - Problem 4.8 [Transfer: compatible residues] ★★
  - Problem 4.9 [Two proofs and Core: preservation, reflection, creation] ★★★
  - Problem 4.10 [Core: limits represent cones] ★★★

**Chapter 5. Adjunctions, tensor–Hom, induction, and Galois theory**

  - Prerequisite: when cosets form a group ★★
  - Problem 5.1 [Core: examples before identities] ★★
  - Problem 5.2 [Core: the calculus of mates] ★★★
  - Problem 5.3 [Core: tensor–Hom and change of scalars] ★★★
  - Problem 5.4 [Transfer: induction and coinduction] ★★
  - Problem 5.5 [Core: adjoints preserve the correct side] ★★
  - Problem 5.6 [Transfer: reflections and fixed points] ★★
  - Problem 5.7 [Two proofs and Core: adjunctions compose; transitivity of induction] ★★★
  - Prerequisite: field extensions and degree ★★
  - Prerequisite: Dedekind independence and Artin's theorem ★★★
  - Prerequisite: splitting fields and Galois extensions ★★★
  - Prerequisite: Hilbert's Nullstellensatz over $\mathbb C$ ★★★ (Challenge)
  - Problem 5.8 [Two proofs: the fundamental theorem of Galois theory] ★★★
  - Prerequisite: metric spaces and completeness ★★
  - Problem 5.9 [Transfer: completion is a reflection] ★★★
  - Problem 5.10 [Extension: an adjoint existence proof] ★★★

**Chapter 6. Exactness, splitting, and Maschke's theorem**

  - Problem 6.1 [Core: modules are abelian] ★★
  - Problem 6.2 [Core: split exactness] ★★
  - Problem 6.3 [Two proofs: one-sided exactness of tensor and Hom] ★★
  - Problem 6.4 [Two proofs: Maschke's theorem] ★★★
  - Problem 6.5 [Transfer: modular failure] ★★
  - Problem 6.6 [Core: snake lemma by lifting] ★★★
  - Problem 6.7 [Core and Two proofs: the five lemma, and checking on free modules] ★★★
  - Problem 6.8 [Core: categorical images in modules and beyond] ★★★

**Chapter 7. Monads and their algebras**

  - Problem 7.1 [Core: flattening] ★★
  - Problem 7.2 [Transfer: recover the operations] ★★
  - Problem 7.3 [Core: two adjunctions] ★★
  - Problem 7.4 [Core: comparison and limits] ★★★
  - Problem 7.5 [Transfer: closure operators] ★★
  - Prerequisite: finite probability and Markov chains ★
  - Problem 7.6 [Transfer: probability as a monad] ★★
  - Problem 7.7 [Extension: guided monadicity] ★★★

**Chapter 8. Monoidal and closed categories**

  - Problem 8.1 [Core: coherence on generators] ★★
  - Problem 8.2 [Transfer: tensor of representations] ★★
  - Problem 8.3 [Transfer: character as a computational invariant] ★★
  - Prerequisite: trace and tensor bases ★
  - Problem 8.4 [Transfer: duals and traces] ★★★
  - Problem 8.5 [Transfer: order as logic] ★★
  - Problem 8.6 [Core: monoids in different categories] ★★
  - Prerequisite: homotopy groups and topological groups ★★
  - Problem 8.7 [Two proofs: Eckmann–Hilton] ★★★
  - Problem 8.8 [Transfer: exponentials and where they fail] ★★★
  - Problem 8.9 [Transfer: suspension and loops] ★★★

**Chapter 9. Filtered colimits, finality, ends, and coends**

  - Problem 9.1 [Core: eventual equality] ★★★
  - Problem 9.2 [Core: filtered colimits and exactness] ★★★
  - Problem 9.3 [Core: finality] ★★★
  - Problem 9.4 [Transfer: stalks] ★★
  - Problem 9.5 [Core: ends and coends by equalizers] ★★
  - Problem 9.6 [Transfer: balanced tensor as a coend] ★★
  - Problem 9.7 [Two proofs: localization is exact] ★★★
  - Problem 9.8 [Extension: finitely presented means compact] ★★★

**Chapter 10. Resolutions, Tor, Ext, and group cohomology**

  - Problem 10.1 [Core: homology is a functor] ★★
  - Problem 10.2 [Core: resolutions exist and compare] ★★★
  - Problem 10.3 [Core: derived functors are well defined] ★★
  - Problem 10.4 [Transfer: the first two calculations] ★★
  - Problem 10.5 [Core: extensions] ★★★
  - Problem 10.6 [Transfer: ordinary and modular characteristic] ★★
  - Problem 10.7 [Transfer: a periodic resolution] ★★★
  - Prerequisite: enough injectives and dimension shifting ★★★ (Challenge)
  - Problem 10.8 [Transfer: group cohomology in low degrees] ★★★
  - Problem 10.9 [Two proofs: extensions of the trivial representation] ★★

**Chapter 11. Kan extensions**

  - Problem 11.1 [Core: restriction has adjoints when extensions exist] ★★
  - Problem 11.2 [Core: the pointwise formula] ★★★
  - Problem 11.3 [Transfer: induction and coinduction without scalars] ★★★
  - Problem 11.4 [Transfer: boundary data] ★★
  - Problem 11.5 [Extension: coend formula] ★★★
  - Problem 11.6 [Core: density] ★★★
  - Problem 11.7 [Core: recover an adjoint as a Kan extension] ★★★
  - Problem 11.8 [Extension: geometric realization and singular sets] ★★★

**Chapter 12. Capstones**

- *12A. Representations: three ways to induce*
  - Problem 12.1 [Cosets and colimits] ★★
  - Problem 12.2 [Ordinary characteristic] ★★★
  - Problem 12.3 [Modular characteristic] ★★★
- *12B. Fundamental groupoids and gluing*
  - Prerequisite: compactness of the square and Lebesgue numbers ★★
  - Problem 12.4 [Divide paths] ★★★
  - Problem 12.5 [Divide homotopies] ★★★
  - Problem 12.6 [A based payoff] ★★★
- *12C. Sheaves from local data*
  - Problem 12.7 [Gluing as an equalizer] ★★
  - Problem 12.8 [Stalkwise tests] ★★★
- *12D. Affine geometry: tensor becomes a fiber product*
  - Prerequisite: the sheaf property on basic opens ★★★ (Challenge)
  - Problem 12.9 [Localization and restrictions] ★★
  - Problem 12.10 [The affine fiber product] ★★★
  - Problem 12.11 [A nonreduced fiber] ★★
- *12E. Convergence, the ultrafilter monad, and Stone–Čech*
  - Prerequisite: the ultrafilter lemma ★★
  - Problem 12.12 [Compactness and uniqueness] ★★
  - Problem 12.13 [The monad] ★★★
  - Problem 12.14 [Recover the topology] ★★★
  - Prerequisite: Tychonoff's theorem via ultrafilters ★★
  - Prerequisite: Urysohn's lemma and the cube embedding ★★★ (Challenge)
  - Problem 12.15 [Two proofs: the Stone–Čech compactification of a set] ★★★
- *12F. From spaces to chain complexes*
  - Problem 12.16 [From composition to a differential] ★★
  - Problem 12.17 [What degree zero remembers] ★★
- *12G. Dualities*
  - Prerequisite: lattices and Boolean algebras ★
  - Problem 12.18 [Finite Stone duality] ★★★
  - Prerequisite: characters of finite abelian groups ★★
  - Problem 12.19 [The dual group is exact] ★★
  - Prerequisite: the structure of finite abelian groups ★★
  - Problem 12.20 [Two proofs: Pontryagin duality for finite abelian groups] ★★★
  - Problem 12.21 [The Fourier transform as a duality] ★★★
- *12H. Covering spaces and the Galois correspondence*
  - Prerequisite: covering maps and path lifting ★★
  - Problem 12.22 [The fiber functor] ★★
  - Prerequisite: van Kampen with several base points ★★★
  - Problem 12.23 [Two proofs: $\pi_1(S^1)\cong\mathbb Z$] ★★★
  - Prerequisite: constructing the universal cover ★★★ (Challenge)
  - Problem 12.24 [Coverings are $\pi_1$-sets] ★★★
  - Problem 12.25 [Transfer: a Galois correspondence without fields] ★★★
- *12I. Smooth manifolds as local data*
  - Prerequisite: bump functions ★★
  - Prerequisite: the inverse function theorem ★★★ (Challenge)
  - Prerequisite: smooth manifolds and smooth maps ★★
  - Prerequisite: Hadamard's lemma ★★
  - Prerequisite: partitions of unity ★★★ (Challenge)
  - Prerequisite: compact manifolds embed in Euclidean space ★★★
  - Prerequisite: vector bundles ★★★
  - Prerequisite: differential forms ★★★
  - Prerequisite: the Poincaré lemma and homotopy invariance ★★★ (Challenge)
  - Problem 12.26 [Manifolds as locally ringed spaces] ★★
  - Problem 12.27 [Transfer: points are characters] ★★★
  - Problem 12.28 [Two proofs: the chain rule and the tangent space] ★★★
  - Problem 12.29 [Vector bundles are projective modules (Serre–Swan)] ★★★
  - Problem 12.30 [De Rham cohomology: functoriality, Mayer–Vietoris, and fine resolutions] ★★★
  - Problem 12.31 [Two proofs: $H^1_{dR}(S^1)\cong\mathbb R$] ★★

**Back matter:** Cited theorems · Pattern atlas · Notation index · Further reading.
