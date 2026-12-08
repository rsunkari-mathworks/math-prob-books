import re, os
# Run from the repository root:  python3 analysis/tools/prompts.py
SG = "Category-Theory-Through-Problems-Style-Guide-v3.md"
REQ = "Topology-Book-Requirements-from-Analysis-Series-v1.md"
CT = "Category-Theory-Through-Problems-v3.md"
CTSOL = "Category-Theory-Through-Problems-Hints-and-Solutions-v2.md"
NOTES = ["Real-Analysis-Revision-Topology-Foundations.md", "Real-Analysis-Revision-Arzela-Ascoli.md"]
ROAD = "Road-to-Modular-Forms.pdf"
TEX1, TEX2 = "Topology-I-Exports-v1.md", "Topology-II-Exports-v1.md"

B = {
 "I":   dict(folder="analysis/book-1-metric-measure", title="Metric Spaces and Measure",
             outline="Analysis-Through-Problems-I-Metric-Spaces-and-Measure-Outline-v3.md",
             parts=[("A", "Metric foundations", [1, 2], "I-E1 to I-E12"), ("B", "Measure and integration", [3, 4, 5, 6], "I-E13 to I-E26")],
             toolkit=1, batches=[[1, 2], [3, 4], [5, 6]], imports=[], top=[TEX1]),
 "II":  dict(folder="analysis/book-2-complex", title="Complex Analysis",
             outline="Analysis-Through-Problems-II-Complex-Analysis-Outline-v1.md",
             parts=[("C", "The Cauchy theory", [7, 8], "II-E1 to II-E8"), ("D", "Families, products, and harmonic functions", [9, 10, 11], "II-E9 to II-E21")],
             toolkit=7, batches=[[7, 8], [9, 10, 11]], imports=["I"], top=[TEX1, TEX2]),
 "III": dict(folder="analysis/book-3-functional", title="Functional Analysis and Fourier Analysis",
             outline="Analysis-Through-Problems-III-Functional-and-Fourier-Analysis-Outline-v1.md",
             parts=[("E", "Banach and Hilbert spaces", [12, 13, 14, 15], "III-E1 to III-E8"), ("F", "Duality, operators, and Fourier analysis", [16, 17, 18], "III-E9 to III-E16")],
             toolkit=12, batches=[[12, 13], [14, 15], [16, 17, 18]], imports=["I", "II"], top=[TEX1]),
 "IV":  dict(folder="analysis/book-4-where-analyses-meet", title="Where the Analyses Meet",
             outline="Analysis-Through-Problems-IV-Where-the-Analyses-Meet-Outline-v1.md",
             parts=[("G", "Number theory", [19, 20, 21, 22], None), ("H", "Operators and fixed points", [23, 24, 25, 26], None)],
             toolkit=None, batches=[[19, 20], [21, 22], [23, 24], [25, 26]], imports=["I", "II", "III"], top=[TEX2]),
}
O1 = B["I"]["outline"]
def P(r): return f"Analysis-Through-Problems-{r}"
def L(r): return f"{P(r)}-Ledger-v1.md"
def EX(r): return f"Analysis-{r}-Exports-v1.md"
def ch(n): return f"{n:02d}"
for r, b in B.items():
    s = open(os.path.join(b["folder"], b["outline"]), encoding="utf-8").read()
    b["titles"] = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^#### Chapter (\d+)\. (.+)$', s, re.M)}

STD = """Standing rules (section 9 of the Book I outline, which apply to all four analysis books):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases. Name the pattern (Book I outline, section 3) wherever an argument instantiates one.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Every theorem with several hypotheses gets a part asking which are needed, with a counterexample for each one dropped. Where quantifier order carries the content, write the quantifiers out.
- Define every term before use, or point to its definition. Use only earlier problems, the toolkit, the imports listed in your outline's section 7 and in the ledger, and the reader's background. Anything else becomes a prerequisite problem. Insert problems where they belong and renumber only within your own chapter.
- Cite imported results by book and number, with their export label, for example "Book I, 2.5 (I-E8)" or "Topology I, 13.3 (E3)". If the source's exports table is not yet in the repository, use the provisional number from your outline and mark it "(provisional)".
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, every Theorem (cited) listed in the ledger, and no "simply", "clearly" or "it is easy to see".
- Depth matters more than speed; take the space you need."""

SPECIAL = {
 1: """The reader's own notes are attached (analysis/sources). They show what the reader has proved and in what words. T2(b), T3 and 1.1(d) close the reader's open exercises: give them full guidance. In 1.12(b) the reader has done the Baire proof; ask only for its outline and the two delicate points, and put the effort into the Takagi function in 1.12(a). Place the Bridge on B(X) just before 1.3; do not use 1.8 there. In 1.6, make the weighted (Bielecki) norm its own lettered part. Use the running example x^n in T1.""",
 2: """2.2 is a review problem (the reader has done both proofs; see the attached notes): ask for the skeleton and the comparison, and keep it to one page. 2.3 is the reader's open item: give it full guidance, with a Bridge on why compactness of a subset does not depend on the ambient space. 2.5 imports Topology I, 13.5(b) (E8). In 2.13(a), make the variance identity its own part. In 2.10, every dropped hypothesis gets its own counterexample.""",
 3: """This is the reader's first measure theory: motivate every definition with a Background paragraph or a Bridge. Flag every use of choice (3.1 at least). Place the prerequisite on sums in [0,∞] before 3.1 and the π–λ prerequisite before 3.9. Name the ε 2⁻ⁿ pattern every time it is used; a Worked example with m*(Q)=0 is a good place to introduce it. Prove the Cantor function's properties in 3.11(b), because 3.13 and 6.7 use them.""",
 4: """Introduce the escaping bumps (tall spike, sliding bump, escape to infinity) as a named running example in 4.5; later chapters refer back to them. 4.10(c), Volterra's function, is a Challenge part built in guided steps on a fat Cantor set. 4.13(c) is a Theorem (cited), for discussion only. 4.14(a) must use only Tonelli and a one-dimensional substitution: no polar coordinates.""",
 5: """5.4 and 5.9 import Topology I, 13.3 (E3) and 11.6 (E4). Include the explicit piecewise-linear argument on R, so that the line never depends on the topology book. Prove the summable series test as its own part of 5.2. In 5.7, justify every missing arrow with a named escaping bump, including the typewriter sequence. 5.10(b) must be self-contained; cross-reference Topology I, 10.5 (Nets and Filters 7.5).""",
 6: """6.3 is the center of the chapter: name density plus estimate, and compare with 5.5. Both proofs in 6.5 must end with ∫f' ≤ f(b)−f(a). 6.10(b) is harder than it looks: check your guided route carefully, rate it ★★★ or mark it Challenge if needed, and record the decision in the ledger. 6.11 is a maximality argument done by hand; make the greedy choice explicit. 6.13 states Radon–Nikodym precisely, without proof.""",
 7: """Also draft Book II's opening toolkit (T1–T2) before Chapter 7, under `# Opening toolkit: two arguments from Book I, made complex` with anchor chapter-0. Read problems R1–R13 and R17 of the attached Road to Modular Forms list: this chapter takes them over, keeping their thread of proving everything without assuming f' continuous. The author should recognize each problem. 7.9(b) imports Topology II, 3.10 (E20).""",
 8: """Read R14–R18 of the attached Road to Modular Forms list. 8.1(b), 8.3 and 8.4(b) import Topology II (E16–E19). The Two proofs pairs 8.1 and 8.4 are analysis against topology: be honest about which proof is longer. 8.13 is the first door to modular forms; keep it concrete.""",
 9: """9.1 imports Topology I, 13.5(c) and 14.1–14.2 (E8, E9). 9.3 uses Book I, 2.5 (I-E8): read that problem's statement in the Book I exports table or ledger. 9.6(b), Koebe's construction, needs a fully guided convergence argument. 9.7 collects the equivalent forms of simple connectivity; say for each implication whether it is topological or analytic.""",
 10: """Read R19–R46 of the attached Road to Modular Forms list: this chapter takes them over (the mapping is in section 7 of the outline). 10.11(d) imports Book I, Part B results (I-E14 to I-E18); give the Riemann-integral alternative where the outline says so. 10.13 must deliver the vertical decay of |Γ(σ+it)|, which Book IV, 19.6 needs.""",
 11: """11.3–11.4 present the Poisson kernel as an approximate identity (Book I, 5.6 (I-E21)): name the pattern. 11.10 (Hadamard) is needed by Book IV, 19.6: keep the statement exactly as in the outline, with the canonical-product estimate as a Challenge part.""",
 12: """Also draft Book III's opening toolkit (T1–T2) before Chapter 12, under `# Opening toolkit: two arguments from Books I and II, made linear` with anchor chapter-0. 12.4 settles Book I, 2.15 and 2.9: cite them. 12.8 cites Book II, 9.10 (II-E9).""",
 13: """13.1(b) is the elementary proof of uniform boundedness (Sokal's lemma and a gliding hump): guide it fully, because the comparison in (c) depends on it. 13.5(c) is a Challenge part.""",
 14: """Flag every use of choice. 14.5(b) uses Topology I, 15.4 (E14) or the ultralimits of Topology I, 8.8 (Nets and Filters 5.8). 14.6(b) is a Theorem (cited), for discussion only.""",
 15: """15.6 settles Book I, 6.13(c): cite it. 15.5(c) compares with Book II, 10.4 (II-E11).""",
 16: """16.3 imports Tychonoff (Topology I, 9.3 (E11)); 16.7 imports Topology I, 13.3 and 13.4 (E3, E5) and Book I, 3.6 (I-E13). 16.6 settles Book I, 5.12. Place the prerequisite on Radon measures just before 16.7.""",
 17: """17.4(c) is where the three analyses meet (Liouville from Book II, 7.7 (II-E2), Hahn–Banach, completeness): say so explicitly. 17.6 settles the contrast promised in Book I, 1.7.""",
 18: """18.3(b) settles the third Weierstrass proof promised in Book I, 2.13(c). 18.7(b) imports Book II, 10.3 and 8.6 (II-E11, II-E7). 18.10 cross-references CT 12.19–12.21 (the category theory book is an optional attachment). 18.11 is the book's exit: name where each of the four ideas entered.""",
 19: """This is a capstone: open with the Prerequisites line given in the outline, then the Core proof path. Read the Gamma and zeta milestones (3–4) of the attached Road to Modular Forms list. 19.2(b) needs a fully guided contour route.""",
 20: """Capstone: open with its Prerequisites line. 20.3 follows Zagier's exposition of Newman's proof; 20.4(b) proves the Wiener–Ikehara theorem in full, with guidance.""",
 21: """Capstone: open with its Prerequisites line. 21.4(b) is the elementary proof; guide it completely. 21.6(b) is a Challenge part.""",
 22: """Capstone: open with its Prerequisites line. Read R47, R48 and milestones 5–6 of the attached Road to Modular Forms list: this chapter completes them. Place the prerequisite problem on the fundamental domain just before 22.5. 22.4(a) (Siegel) needs a fully guided limit argument.""",
 23: """Capstone: open with its Prerequisites line. Topology II's outline calls this capstone "IV.19E"; mention that once in the chapter's introduction. 23.1(a) imports Topology II, 7.8 (E21); recall exactly what it assumes.""",
 24: """Capstone: open with its Prerequisites line. 24.2(c) and 24.4(c) must name where real, complex and functional analysis each enter.""",
 25: """Capstone: open with its Prerequisites line. 25.3(b) needs a guided cyclic decomposition by maximality; flag the use of choice.""",
 26: """Capstone: open with its Prerequisites line. 26.4(c) is a Challenge part. 26.6(c) mentions an open problem: say clearly that it is open.""",
}

blocks = {r: [] for r in B}
def block(r, code, title, attach, body, returns):
    a = "\n".join(f"- {x}" if (" " in x or x.startswith("`")) else f"- `{x}`" for x in attach)
    rr = "\n".join(f"- {x}" if (" " in x or x.startswith("`")) else f"- `{x}`" for x in returns)
    blocks[r].append(f"### {code}. {title}\n\n**Attach:**\n\n{a}\n\n**Paste:**\n\n```text\n{body.strip()}\n```\n\n**Expect back:**\n\n{rr}\n")

def import_attach(r):
    b = B[r]; out = []
    for q in b["imports"]:
        out.append(f"`{EX(q)}` (optional: if not yet published, use the provisional numbers in the outline's section 7)")
    for t in b["top"]:
        out.append(f"`{t}` (optional: if not yet published, use the provisional numbers in the outline's section 7)")
    return out

def base(r):
    b = B[r]
    a = [b["outline"]]
    if r != "I": a.append(f"`{O1}` (sections 2, 3 and 9: the series conventions and standing instructions)")
    return a + [SG, L(r)]

for r, b in B.items():
    code = 0
    def nxt():
        global code_
    roman = r
    seq = []
    for pi, (pl, pname, chs, exps) in enumerate(b["parts"]):
        for i, n in enumerate(chs):
            code += 1
            t = b["titles"][n]
            if i == 0 and pi == 0:
                prev = (f"`{P(r)}`: none (this is the first chapter of the book)" if r == "I" else None)
            elif i == 0:
                prev = f"`{P(r)}-Part{b['parts'][pi-1][0]}-v1.md` (the edited previous part)"
            else:
                prev = f"`{P(r)}-Ch{ch(chs[i-1])}-v1.md` (the previous chapter)"
            att = base(r) + import_attach(r)
            if prev and "none" not in prev: att.append(prev)
            if r == "I" and n in (1, 2): att += [f"`{x}` (the reader's own notes)" for x in NOTES]
            if n in (7, 8, 10, 19, 22): att.append(f"`{ROAD}` (the author's problem list)")
            if n == 18: att.append(f"`{CT}` (optional; for the cross-reference to CT 12.19–12.21)")
            tk = (n == b["toolkit"])
            body = f"""You are drafting {'the opening toolkit and ' if tk else ''}Chapter {n} ("{t}") of *Analysis Through Problems {r}: {b['title']}*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order{'; you are the first, so your voice sets the standard for the rest of the series' if (r == 'I' and n == 1) else ''}.

Read section 9 of the Book I outline ({O1}) first: these are your standing instructions{'' if r == 'I' else ', and sections 2–3 there give the series conventions and pattern names'}. Then read your chapter's entry in section 5 of {b['outline']}, together with sections 1–4 and 6–8 of that file; sections 3–6 and 10 of the style guide; the ledger; and {'the previous chapter (or the edited part file), to match voice and depth' if prev and 'none' not in prev else 'the attached sources'}.

Task: draft {'the toolkit and ' if tk else ''}Chapter {n} as planned in the outline, in the house format: {'a Prerequisites line, ' if r == 'IV' else ''}a Core proof path, a Definitions paragraph, worked examples, bridges, the problems with lettered parts, and the Exit problem. Begin the chapter with `<a id="chapter-{n}"></a>` and `# Chapter {n}. {t}`; lettered sections become `##` headings. Do not write Part headings.

{SPECIAL[n]}

Update the ledger: set "Drafted" for this chapter to {'AI' if False else ''}your session code; fill in the problem register rows; add definitions, notation, forward references, choice uses, cited theorems and any change to the outline; record questions for the author.

{STD}"""
            ret = [f"`{P(r)}-Ch{ch(n)}-v1.md`", f"`{L(r)}` (updated)", f"`{P(r)}-Ch{ch(n)}-Notes-v1.md` (solutions-needed list, outline changes, open questions)"]
            seq.append(("draft", n, t, att, body, ret))
        # editor
        code += 1
        files = [f"`{P(r)}-Ch{ch(n)}-v1.md`" for n in chs]
        rng = f"Chapters {chs[0]}–{chs[-1]}" + (" and the toolkit" if b["toolkit"] in chs else "")
        if exps:
            if pi == 0:
                pub = f"Then publish the exports table `{EX(r)}` for {exps}, in the format of section 8 of the outline (Export, Exact statement as proved, Problem number, Hypotheses actually used, Consumed by). Later books are waiting for these numbers: once published they must stay stable."
            else:
                pub = f"Then extend the attached exports table `{EX(r)}` with {exps}, in the same format, keeping the earlier rows unchanged. Later books are waiting for these numbers: once published they must stay stable."
        else:
            pub = "Book IV has no exports table. Instead, list in your report every problem that the topology or geometry books cross-reference."
        att = base(r) + import_attach(r) + files + ["all the Notes files for these chapters"]
        if exps and pi > 0: att.append(f"`{EX(r)}` (the current copy)")
        if pi > 0: att.append(f"`{P(r)}-Part{b['parts'][pi-1][0]}-v1.md` (optional; the edited previous part, for reference only)")
        body = f"""You are the editor for Part {pl} ("{pname}", {rng}) of *Analysis Through Problems {r}: {b['title']}*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the Book I outline ({O1}): its rules for editor agents apply to you. Read your book's outline, the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Replace provisional numbers with confirmed ones wherever the relevant exports table (topology or analysis) is now in the repository, and update the ledger's imports table.
7. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger. After this pass the numbers of this part are frozen.
8. Do not write solutions.

Concatenate the chapters into one part file, beginning with the first chapter{' (and the toolkit before it)' if b['toolkit'] in chs else ''}.

{pub}

Run the style guide's section 10 checks, and `python3 shared/check.py` if you can, on the merged part."""
        ret = [f"`{P(r)}-Part{pl}-v1.md`", f"`{L(r)}` (updated)", f"`{P(r)}-Part{pl}-Editor-Report-v1.md` (what you changed and why; remaining concerns; questions for the author)"] + ([f"`{EX(r)}`"] if exps else [])
        seq.append(("edit", pl, pname, att, body, ret))
    # solutions
    for k, chs in enumerate(b["batches"], 1):
        pl = [p for p in b["parts"] if chs[0] in p[2]][0][0]
        tk = b["toolkit"] in chs
        desc = ("the opening toolkit and " if tk else "") + ("Chapters " + ", ".join(map(str, chs[:-1])) + f" and {chs[-1]}" if len(chs) > 1 else f"Chapter {chs[0]}")
        att = [b["outline"], f"`{O1}` (sections 2, 3 and 10)" if r != "I" else None, SG, f"`{P(r)}-Part{pl}-v1.md` (the edited part)"] + \
              [f"`{P(r)}-Ch{ch(n)}-Notes-v1.md`" for n in chs] + [f"`{L(r)}` (read it; do not return it)"] + import_attach(r) + [f"`{CTSOL}` (optional; a model of the house format)"]
        att = [a for a in att if a]
        if r == "I" and 1 in chs: att += [f"`{x}` (optional; the reader's own notes)" for x in NOTES]
        body = f"""You are writing the hints and condensed solutions for {desc} of *Analysis Through Problems {r}: {b['title']}*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide and section 10 of the Book I outline. Start each chapter with `## Chapter C`{' (and the toolkit with `## Opening toolkit`)' if tk else ''}. Each entry has a *Hint:* (one to three sentences pointing at the key step) and a condensed *Solution:* that a reader can expand into a full proof, with every key estimate displayed. Two proofs entries give *Proof (a):*, *Proof (b):* and *Comparison:*. Challenge parts get an *Outline:*. Refer to problems by number; do not use anchor links.

Coverage: every ★★ and ★★★ problem, every Two proofs problem, every prerequisite problem{', every toolkit problem' if tk else ''}. A ★ problem may get a one-line note.

Work every problem properly, from its statement and earlier material only, as the reader would. Verify every counterexample by explicit computation, not by assertion. If a statement is false, a hypothesis is missing, a guided step does not work, a hint misleads, a result is used before it is proved, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it "(depends on erratum #k)".

Do not edit the ledger: other sessions may be updating it at the same time. The errata session records your batch."""
        ret = [f"`{P(r)}-Solutions-S{k}-v1.md`", f"`{P(r)}-Errata-S{k}-v1.md` (a table; write \"No errata\" only after checking every ★★★ problem twice)"]
        seq.append(("sol", k, desc, att, body, ret))
    # errata
    for pl, pname, chs, _ in b["parts"]:
        ks = [k for k, bc in enumerate(b["batches"], 1) if bc[0] in chs]
        att = base(r) + [f"`{P(r)}-Part{pl}-v1.md`"] + [f"`{P(r)}-Solutions-S{k}-v1.md`" for k in ks] + [f"`{P(r)}-Errata-S{k}-v1.md`" for k in ks] + ([f"`{EX(r)}`"] if B[r]["parts"][0][3] else [])
        body = f"""You are applying errata to Part {pl} ("{pname}") of *Analysis Through Problems {r}: {b['title']}*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report, because later books cite it. Log every erratum (accepted or rejected) in the ledger's errata log, and set the "Solutions written" and "Errata applied" columns of the ledger's status table for these chapters. Run the style guide's section 10 checks."""
        ret = [f"`{P(r)}-Part{pl}-v1.md` (corrected)", "the corrected solutions files (same names)", f"`{L(r)}` (updated)", f"`{P(r)}-Errata-Report-Part{pl}-v1.md` (accepted, rejected, and why; any export whose statement changed)"] + ([f"`{EX(r)}` (if an export changed)"] if B[r]["parts"][0][3] else [])
        seq.append(("err", pl, pname, att, body, ret))
    # final
    att = base(r) + [f"`{P(r)}-Part{pl}-v1.md`" for pl, _, _, _ in b["parts"]] + [f"`{P(r)}-Solutions-S{k}-v1.md`" for k in range(1, len(b["batches"]) + 1)] + ([f"`{EX(r)}`"] if b["parts"][0][3] else []) + import_attach(r) + [f"`{CTSOL}` (optional; a model for the solutions file's opening)"]
    partlines = "; ".join(f"`\\part{{{pn}}}` before {'the toolkit' if (b['toolkit'] in cs and b['toolkit']==cs[0]) else 'Chapter ' + str(cs[0])}" for _, pn, cs, _ in b["parts"])
    body = f"""You are assembling *Analysis Through Problems {r}: {b['title']}* from its edited and corrected parts. Section 9 of the Book I outline ("Final assembly") and section 4 of your book's outline list your tasks.

1. Write the front matter as specified in section 4 of the outline: the introduction with its required tables (strand table, {'' if r == 'IV' else 'running examples, '}prerequisite index{', the Road to Modular Forms mapping table' if r in ('II', 'IV') else ''}{', the dependency chart of the capstones' if r == 'IV' else ''}); Imported results, with exact statements and confirmed numbers (from the exports tables in the repository; any still provisional are marked so and listed in your report); How to use this book; Reading routes; and Contents.
2. Write the back matter: Cited theorems, Pattern atlas (the pattern names of section 3 of the Book I outline), Notation index, {'Exports, ' if b['parts'][0][3] else ''}Further reading.
3. Concatenate everything into `{P(r)}-v1.md`, inserting the raw LaTeX lines {partlines}.
4. Concatenate the solutions batches into `{P(r)}-Hints-and-Solutions-v1.md`, with a "How to use this file" opening.
5. {'Re-issue the exports table if anything changed.' if b['parts'][0][3] else 'List the problems cross-referenced by the topology or geometry books.'}
6. Build three PDFs with the pipeline in section 9 of the style guide (`shared/build.py`, `shared/header.tex`), using \\doctitleshort{{Analysis Through Problems {r}}}: the book (a new page for every chapter and sub-topic), the workbook (every problem on its own page with workspace), and the solutions.
7. Run every check in section 10 of the style guide across the whole book, render sample pages, and look at them.

Do not change any mathematics, except to fix a clear typo; report anything else you find."""
    ret = [f"`{P(r)}-v1.md` and `.pdf`", f"`{P(r)}-Workbook-v1.pdf`", f"`{P(r)}-Hints-and-Solutions-v1.md` and `.pdf`"] + ([f"`{EX(r)}` (final)"] if b["parts"][0][3] else []) + [f"`{L(r)}` (updated)", "a short report of the checks, including any provisional numbers still left"]
    seq.append(("final", None, None, att, body, ret))

    # emit with codes
    c = 0
    for kind, x, y, att, body, ret in seq:
        c += 1
        code = f"A{r}-{c}"
        body = body.replace("your session code", code)
        if kind == "draft": title = f"Book {r}: {'opening toolkit and ' if x == b['toolkit'] else ''}Chapter {x}. {y}"
        elif kind == "edit": title = f"Book {r}: editor pass on Part {x} ({y})"
        elif kind == "sol": title = f"Book {r}: solutions, batch S{x} ({y})"
        elif kind == "err": title = f"Book {r}: errata pass on Part {x} ({y})"
        else: title = f"Book {r}: final assembly"
        block(r, code, title, att, body, ret)
    b["count"] = c

head = open("analysis/tools/prompts_head.md", encoding="utf-8").read()
names = {"I": "2. Book I: Metric Spaces and Measure", "II": "3. Book II: Complex Analysis",
         "III": "4. Book III: Functional Analysis and Fourier Analysis", "IV": "5. Book IV: Where the Analyses Meet"}
notes = {"I": "Solutions batch S1 (AI-9) can run as soon as Part A is edited (AI-3), in parallel with Part B drafting; then its errata pass (AI-12) must run between two drafting sessions, never at the same time as one, because both return the ledger.",
         "II": "Starts after AI-3. Solutions batch S1 (AII-8) can run as soon as Part C is edited (AII-3), in parallel with Part D drafting.",
         "III": "Starts after AI-8 and AII-3. Solutions batches S1–S2 (AIII-10, AIII-11) can run as soon as Part E is edited (AIII-5).",
         "IV": "Starts after AII-7 and AIII-9. Solutions batches S1–S2 (AIV-11, AIV-12) can run as soon as Part G is edited (AIV-5)."}
body = head
for r in B:
    body += f"\n## {names[r]}\n\n{notes[r]}\n\n" + "\n".join(blocks[r])
open("analysis/Analysis-Agent-Prompts-v1.md", "w", encoding="utf-8").write(body)
print({r: B[r]["count"] for r in B}, "total", sum(B[r]["count"] for r in B))
