import re, os
# Run from the repository root:  python3 shared/tools/prompts.py
LOC = {"Topology-Through-Problems-I-General-Topology-Outline-v2.md": "topology-1-general",
       "Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md": "topology-2-algebraic"}
O1 = "Topology-Through-Problems-I-General-Topology-Outline-v2.md"
O2 = "Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md"
SG = "Category-Theory-Through-Problems-Style-Guide-v3.md"
REQ = "Topology-Book-Requirements-from-Analysis-Series-v1.md"
NF = "nets-and-filters-v2.md"
NFC = "your *Nets and Filters* hints-and-solutions companion"
CT = "Category-Theory-Through-Problems-v3.md"
L = {"I": "Topology-Through-Problems-I-Ledger-v1.md", "II": "Topology-Through-Problems-II-Ledger-v1.md"}
VT = {"I": "Volume I: General Topology", "II": "Volume II: Algebraic Topology"}
OUT = {"I": O1, "II": O2}

def titles(path):
    s = open(os.path.join(LOC[path], path), encoding="utf-8").read()
    return {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^#### Chapter (\d+)\. (.+)$', s, re.M)}
T = {"I": titles(O1), "II": titles(O2)}

def ch(n): return f"{n:02d}"
blocks = []
def block(code, title, attach, body, returns):
    a = "\n".join(f"- `{x}`" if x.endswith(".md") and " " not in x and not x.startswith("`") else f"- {x}" for x in attach)
    r = "\n".join(f"- `{x}`" if (" " not in x and not x.startswith("`")) else f"- {x}" for x in returns)
    blocks.append(f"### {code}. {title}\n\n**Attach:**\n\n{a}\n\n**Paste:**\n\n```text\n{body.strip()}\n```\n\n**Expect back:**\n\n{r}\n")

STD = """Standing rules (from section 9 of the Volume I outline, which apply to both volumes):
- Statements are guided proofs: name the construction and the key step. Add a Bridge before each ★★★ Core problem and a Worked example where it helps. Use concrete test cases.
- Check the mathematics as you write: privately sketch a proof of every problem, make sure each guided step works, and make sure every hypothesis is needed or harmless. If the outline is wrong or too weak, fix it and record the change in the ledger.
- Define every term before use, or point to its definition. Insert problems where they belong and renumber only within your own chapter.
- Do NOT write solutions. List what a solutions agent needs to know in your notes file instead.
- Run the style guide's checks (section 10) on your output: anchors, links, consecutive numbering, a star rating on every problem, and every Theorem (cited) listed in the outline's cited-theorems table."""

# ---------------- Volume I ----------------
block("I-1", "Volume I: opening toolkit and Chapters 1–3 (Part I)",
      [O1, SG, L["I"], REQ, NF, f"`{CT}` (optional; used for the cross-references to CT 4.2 and the 12B prerequisite)"],
      f"""You are drafting the opening toolkit and Chapters 1–3 (Part I) of *Topology Through Problems, Volume I: General Topology*, one book in a series of problem books by the same author. Several agents draft this book, one session each, in order; you are the first.

Read section 9 of the attached outline ({O1}) first. Then read sections 1–5 of the outline for your chapters, sections 3–6 and 10 of the style guide ({SG}), and the ledger. Section 2 of the requirements file lists the exports; E12 (first half) and E13 fall in your chapters. Part 0 of the attached Nets and Filters book supplies T1–T3, 1.5, 2.2 and 3.4: keep its content and adapt it to the house format.

Task: draft the toolkit and Chapters 1–3 exactly as planned in the outline, in the house format, with a Core proof path, definitions, worked examples, bridges and an Exit for each chapter.

{STD}""",
      ["`Topology-Through-Problems-I-Ch01-03-v1.md`", f"`{L['I']}` (updated)", "`Topology-Through-Problems-I-Ch01-03-Notes-v1.md`"])

block("I-2", "Volume I: Part II (Chapters 4–10, the Nets and Filters conversion)",
      [O1, SG, L["I"], REQ, NF, "`Topology-Through-Problems-I-Ch01-03-v1.md`"],
      f"""You are converting the attached book *Nets and Filters* ({NF}) into Part II (Chapters 4–10) of *Topology Through Problems, Volume I: General Topology*. The author learned from this book and likes it: keep its text, order, examples and thesis intact. Change only what the integration rules in the outline's Part II section require.

Read the outline's Part II section closely: the integration rule, the numbering map, the labels-and-stars table, the edits where Part I already proved a result, and the exports. Also read section 9 of the outline, sections 3–6 and 10 of the style guide, and the ledger. The attached Part I file shows the voice and tells you what Part I already proved.

Task:
1. Renumber everything, including every cross-reference inside the text. Check each renumbered reference by hand: a script can mistake decimals in the mathematics for problem numbers.
2. Convert to the house format: problem headers with label and stars, bulleted lettered parts, anchors, a Core proof path and an Exit for each chapter.
3. Turn the book's Introduction into the section "Why nets and filters" at the start of Chapter 4, keeping the dictionary and the three-proofs table (renumbered).
4. Make the edits that point back to Part I.
5. Record every deviation from the original text in the ledger.

{STD}""",
      ["`Topology-Through-Problems-I-Ch04-10-v1.md`", f"`{L['I']}` (updated)", "`Topology-Through-Problems-I-Ch04-10-Notes-v1.md`"])

def editor(code, vol, part, files, extra, outname):
    block(code, f"Volume {vol}: editor pass on {part}",
          [OUT[vol], SG, L[vol], REQ] + ([O1] if vol == "II" else []) + [f"`{f}`" for f in files] + ["all the Notes files for these chapters"],
          f"""You are the editor for {part} of *Topology Through Problems, {VT[vol]}*. Each chapter was drafted by a different agent. Your job is to make the part read as one book.

Read section 9 of the outline ({O1 if vol=='I' else O2 + ' and section 9 of the Volume I outline it refers to'}): its rules for editor agents apply to you. Read the style guide, the ledger, every chapter file attached, and the chapter notes.

Task:
1. Make voice, depth and star calibration uniform across the part.
2. Remove duplicated material, fill definition gaps, and make the Core proof paths consistent.
3. Verify every cross-reference and every forward promise in the ledger.
4. Check each problem mathematically at the level of "is the statement true, and do the guided steps work". Fix what is wrong, and record each fix in the ledger's changes and errata logs.
5. Confirm the problem number of every export in this part, in the ledger's exports table.
6. Do not renumber unless something is genuinely out of place. If you must, add a concordance to the ledger.
7. Do not write solutions.
{extra}
Run the style guide's section 10 checks on the merged part.""",
          [f"`{outname}`", f"`{L[vol]}` (updated)", f"`{outname.replace('-v1.md','-Editor-Report-v1.md')}` (what you changed and why; remaining concerns)"] + (["`Topology-I-Exports-v1.md`" if vol=="I" else "`Topology-II-Exports-v1.md`"] if "exports table" in extra else []))

editor("I-3", "I", "Parts I–II (toolkit and Chapters 1–10)", ["Topology-Through-Problems-I-Ch01-03-v1.md", "Topology-Through-Problems-I-Ch04-10-v1.md"],
       "Also check that Part II still reads like the original Nets and Filters book; the author values its voice.\n"
       "Then publish the first version of the exports table, `Topology-I-Exports-v1.md`, as described in section 8 of the outline. It contains: (i) the complete old → new numbering map for every Nets and Filters problem, from Part 0 to the Epilogue, in a table with columns NF number | New number | Notes (any deviation); the analysis series cites NF 1.7 and 7.5 (now 4.7 and 10.5); (ii) exports E11, E12 and E13, in the format of section 5 of the requirements file (Export, Exact statement as proved, Problem number, Hypotheses actually used, Consumed by). Once published, these numbers must stay stable.\n", "Topology-Through-Problems-I-Part1-2-v1.md")

def chapter(code, vol, n, attach_extra, special, prev):
    t = T[vol][n]
    att = [OUT[vol], SG, L[vol]] + ([O1] if vol == "II" else []) + attach_extra + [prev]
    body = f"""You are drafting Chapter {n} ("{t}") of *Topology Through Problems, {VT[vol]}*, one book in a series of problem books by the same author. Several agents draft this book, one chapter per session, in order.

Read section 9 of {'the outline' if vol=='I' else 'the Volume I outline (' + O1 + '), which this volume follows'}: these are your standing instructions. Then read your chapter's entry in section 5 of {OUT[vol]}, together with sections 1–4 of that file; sections 3–6 and 10 of the style guide; the ledger; and the previous chapter (or the edited part file), to match voice and depth.

Task: draft Chapter {n} as planned in the outline, in the house format: a Core proof path, a Definitions paragraph, worked examples, bridges, the problems, and an Exit.
{special}

{STD}"""
    block(code, f"Volume {vol}: Chapter {n}. {t}", att, body,
          [f"`Topology-Through-Problems-{vol}-Ch{ch(n)}-v1.md`", f"`{L[vol]}` (updated)", f"`Topology-Through-Problems-{vol}-Ch{ch(n)}-Notes-v1.md`"])

exportsI = {11: "E1, E2, E4", 12: "E6", 13: "E3, E5, E7, E8", 14: "E9, E10", 15: "E14", 16: "E15"}
ctI = {11: "CT 12E prerequisites (Urysohn, cube embedding)", 14: "CT 8.8(d)", 15: "CT 12.15"}
for n in range(11, 17):
    extra = [REQ]
    if n in ctI: extra.append(f"`{CT}` (optional; for the cross-reference to {ctI[n]})")
    prev = "`Topology-Through-Problems-I-Part1-2-v1.md` (the edited Parts I–II)" if n == 11 else f"`Topology-Through-Problems-I-Ch{ch(n-1)}-v1.md`"
    sp = f"\nThis chapter contains the analysis-series exports {exportsI[n]}. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger."
    if n == 11: sp += "\nThe reader has forgotten Urysohn's lemma and Tietze's theorem: build them carefully from scratch, with a bridge."
    if n == 12: sp += "\nThe reader has forgotten Munkres Chapter 6 (metrization and paracompactness): no step may be left to recall."
    if n == 13: sp += "\nFor E8 (13.5), state and prove the explicit exhaustion both for an open subset of R^d and for an open subset of C, exactly as in the outline: Analysis Book I uses the R^d form (its Problem 2.5) and Analysis Book II the C form."
    if n == 14: sp += "\nLemmas A and B in 14.4 are the reader's own open exercises. Make them full problems, with enough guidance to be done independently."
    chapter(f"I-{n-7}", "I", n, extra, sp, prev)

editor("I-10", "I", "Part III (Chapters 11–16)", [f"Topology-Through-Problems-I-Ch{ch(n)}-v1.md" for n in range(11, 17)] + ["Topology-I-Exports-v1.md"],
       "Then extend the attached exports table `Topology-I-Exports-v1.md` (first published by the Parts I–II editor) with E1–E10, E14 and E15, in the same format, keeping the Nets and Filters numbering map and the E11–E13 rows unchanged. The analysis agent is waiting for these numbers (Book I imports E3, E4, E8, E10 and E11): once published they must stay stable.\n", "Topology-Through-Problems-I-Part3-v1.md")

def solutions(code, vol, label, chapters_desc, partfile, extra_attach, extra_text, sname):
    block(code, f"Volume {vol}: solutions, {label}",
          [OUT[vol], SG, f"`{partfile}`", "the Notes files for these chapters", L[vol]] + extra_attach +
          ["`Category-Theory-Through-Problems-Hints-and-Solutions-v2.md` (optional; a model of the house format)"],
          f"""You are writing the hints and condensed solutions for {chapters_desc} of *Topology Through Problems, {VT[vol]}*. Other agents drafted and edited the book; you did not write it, and your fresh eyes are part of the point.

Format: section 7 of the style guide. Each entry has a *Hint:* and a condensed *Solution:* that a reader can expand into a full proof. Two, Three and Four proofs entries give each proof and a short *Comparison:*. Challenge prerequisites get an *Outline:*.

Coverage: every ★★ and ★★★ problem, every Two, Three and Four proofs problem, and every prerequisite problem. A ★ problem may get a one-line note.
{extra_text}
Work every problem properly. If a statement is false, a hypothesis is missing, a guided step does not work, or a star rating is clearly off, do NOT paper over it. Record an erratum with: location; the problem; a proposed fix; whether the fix changes the statement; and your confidence (certain, likely, or worth a second look). Write the solution for the corrected statement, and mark it as depending on that erratum.""",
          [f"`Topology-Through-Problems-{vol}-Solutions-{sname}-v1.md`", f"`Topology-Through-Problems-{vol}-Errata-{sname}-v1.md` (a table; empty if no errata)"])

P12 = "Topology-Through-Problems-I-Part1-2-v1.md"; P3 = "Topology-Through-Problems-I-Part3-v1.md"
solutions("I-11", "I", "batch S1 (toolkit and Chapters 1–3)", "the opening toolkit and Chapters 1–3", P12, [], "", "S1")
solutions("I-12", "I", "batch S2 (Chapters 4–6)", "Chapters 4–6 (the first chapters of the Nets and Filters part)", P12, [NFC],
          "\nAlso attached is the author's original Nets and Filters companion. Adapt its hints and solutions, renumbered by the numbering map in the outline's Part II section, and add entries wherever the house coverage rule requires more. Keep its good proofs; improve unclear ones.\n", "S2")
solutions("I-13", "I", "batch S3 (Chapters 7–8)", "Chapters 7–8", P12, [NFC], "\nAdapt the author's Nets and Filters companion, as in batch S2.\n", "S3")
solutions("I-14", "I", "batch S4 (Chapters 9–10)", "Chapters 9–10", P12, [NFC], "\nAdapt the author's Nets and Filters companion, as in batch S2.\n", "S4")
solutions("I-15", "I", "batch S5 (Chapters 11–13)", "Chapters 11–13", P3, [REQ], "\nThese chapters contain exports to the analysis series. Check especially that each export is proved in the form the requirements file states.\n", "S5")
solutions("I-16", "I", "batch S6 (Chapters 14–16)", "Chapters 14–16", P3, [REQ], "\nThese chapters contain exports; check them as in batch S5.\n", "S6")

def errata(code, vol, part, partfile, batches, sol_files):
    block(code, f"Volume {vol}: errata pass on {part}",
          [OUT[vol], SG, L[vol], f"`{partfile}`"] + [f"`{x}`" for x in sol_files] + [f"`Topology-Through-Problems-{vol}-Errata-{b}-v1.md`" for b in batches],
          f"""You are applying errata to {part} of *Topology Through Problems, {VT[vol]}*. Solutions agents worked every problem and recorded errata.

For each erratum:
1. Verify it yourself. Reject it if it is mistaken, and say why.
2. If it is valid, fix the book with the smallest change that makes the problem correct and still well guided.
3. If the fix changes a statement, update the affected solutions entry so the two agree.

Do not renumber. Keep export numbers stable. If an export statement changes, update the published exports table and flag it in your report for the analysis agent. Log every erratum (accepted or rejected) in the ledger's errata log. Run the style guide's section 10 checks.""",
          [f"`{partfile}` (corrected)", "the corrected solutions files", f"`{L[vol]}` (updated)", f"`Topology-Through-Problems-{vol}-Errata-Report-{part.split()[0]}-v1.md` (accepted, rejected, and why)"])

errata("I-17", "I", "Parts I–II", P12, ["S1", "S2", "S3", "S4"], [f"Topology-Through-Problems-I-Solutions-S{i}-v1.md" for i in range(1, 5)])
errata("I-18", "I", "Part III", P3, ["S5", "S6"], ["Topology-Through-Problems-I-Solutions-S5-v1.md", "Topology-Through-Problems-I-Solutions-S6-v1.md"])

def final(code, vol, parts, sols, extra):
    block(code, f"Volume {vol}: final assembly",
          [OUT[vol], SG, L[vol], REQ] + ([O1] if vol == "II" else []) + [f"`{p}`" for p in parts] + [f"`{s}`" for s in sols] + extra,
          f"""You are assembling *Topology Through Problems, {VT[vol]}* from its edited and corrected parts. Section 9 of the Volume I outline ("Final assembly") lists your tasks.

1. Write the front matter as specified in section 4 of the outline: the introduction with its required tables (mapping tables; {'list of choice uses' if vol=='I' else 'imports from Volume I, using the confirmed Volume I numbers from its ledger'}), How to use this book, Reading routes, and Contents.
2. Write the back matter: Cited theorems, Pattern atlas, Notation index, Exports, Further reading.
3. Concatenate everything into `Topology-Through-Problems-{vol}-v1.md`.
4. Concatenate the solutions batches into `Topology-Through-Problems-{vol}-Hints-and-Solutions-v1.md`, with a "How to use this file" opening.
5. Re-issue the exports table if anything changed.
6. Build three PDFs with the pipeline in section 9 of the style guide, using \\doctitleshort{{Topology Through Problems {vol}}}: the book (a new page for every chapter and sub-topic), the workbook (every problem on its own page with workspace), and the solutions.
7. Run every check in section 10 of the style guide across the whole volume, render sample pages, and look at them.

Do not change any mathematics, except to fix a clear typo; report anything else you find.""",
          [f"`Topology-Through-Problems-{vol}-v1.md` and `.pdf`", f"`Topology-Through-Problems-{vol}-Workbook-v1.pdf`", f"`Topology-Through-Problems-{vol}-Hints-and-Solutions-v1.md` and `.pdf`", f"`Topology-{vol}-Exports-v1.md` (final)", "a short report of the checks"])

final("I-19", "I", [P12, P3], [f"Topology-Through-Problems-I-Solutions-S{i}-v1.md" for i in range(1, 7)], [])
partI_end = len(blocks)

# ---------------- Volume II ----------------
partsII = {1: range(1, 7), 2: range(7, 12), 3: range(12, 16), 4: range(16, 21)}
exportsII = {2: "E16", 3: "E17, E18, E19, E20", 7: "E21", 9: "E22"}
ctII = {1: "CT 2.9", 2: "CT 2.8, 8.7", 3: "CT 12H prerequisites, 12.23", 4: "CT 12.4–12.6", 5: "CT 12.22–12.25", 6: "CT 10.8(e), 11.8",
        7: "CT 10.1, 12.16–12.17", 11: "CT 10.4", 12: "CT 10.5", 16: "CT 8.7, 8.9", 17: "CT 8.9", 19: "CT 3.5, 11.8"}
code = 1
for p, rng in partsII.items():
    for n in rng:
        extra = []
        if n in exportsII: extra.append(REQ)
        if n in (1, 3, 4, 7, 17): extra.append(f"`{L['I']}` (latest; for the exact statements of imported Volume I results)")
        if n in ctII: extra.append(f"`{CT}` (optional; for the cross-reference to {ctII[n]})")
        first = n == rng.start
        prev = (f"`Topology-Through-Problems-II-Part{p-1}-v1.md` (the edited previous part)" if (first and p > 1)
                else ("(nothing further: this is the first chapter)" if n == 1 else f"`Topology-Through-Problems-II-Ch{ch(n-1)}-v1.md`"))
        sp = ""
        if n in exportsII:
            sp += f"\nThis chapter contains the analysis-series exports {exportsII[n]}. Prove each exactly as stated in section 3 of the requirements file, or in a stronger form, and record its problem number in the ledger. Analysis Book II depends on them."
        if n in (2, 3, 4, 5, 7):
            sp += "\nThis chapter re-proves material from the category theory book. Re-prove it in full (repetition across books is intended), in this book's voice, and cross-reference the CT problem."
        if n == 20:
            sp += "\nFor 20.1, decide between citing the existence of Steenrod squares and giving a guided outline of the construction with the hard steps cited. Record the decision in the ledger."
        if n in (13, 14):
            sp += "\nVerify every Hatcher theorem number you cite against Hatcher's book. Numbers in the outline marked '?' or given from memory are provisional."
        chapter(f"II-{code}", "II", n, extra, sp, prev); code += 1
    files = [f"Topology-Through-Problems-II-Ch{ch(n)}-v1.md" for n in rng]
    ex = ("Then publish the exports table `Topology-II-Exports-v1.md` for E16–E20, in the format of section 5 of the requirements file. E21 and E22 are added after Part II is edited. The analysis agent is waiting for these numbers: once published they must stay stable.\n" if p == 1 else
          ("Then add E21 and E22 to `Topology-II-Exports-v1.md` (attach the current copy).\n" if p == 2 else ""))
    editor(f"II-{code}", "II", f"Part {['I','II','III','IV'][p-1]} (Chapters {rng.start}–{rng.stop-1})", files, ex, f"Topology-Through-Problems-II-Part{p}-v1.md"); code += 1

batches = [("S1", "Chapters 1–2", 1), ("S2", "Chapter 3", 1), ("S3", "Chapters 4–5", 1), ("S4", "Chapter 6", 1),
           ("S5", "Chapters 7–8", 2), ("S6", "Chapters 9–11", 2), ("S7", "Chapters 12–13", 3), ("S8", "Chapters 14–15", 3),
           ("S9", "Chapters 16–17", 4), ("S10", "Chapters 18–20", 4)]
for b, desc, p in batches:
    solutions(f"II-{code}", "II", f"batch {b} ({desc})", desc, f"Topology-Through-Problems-II-Part{p}-v1.md",
              [REQ] if b in ("S2", "S5", "S6") else [],
              "\nThese chapters contain exports to the analysis series; check them against the requirements file.\n" if b in ("S2", "S5", "S6") else "", b); code += 1
for p in range(1, 5):
    bs = [b for b, _, q in batches if q == p]
    errata(f"II-{code}", "II", f"Part {['I','II','III','IV'][p-1]}", f"Topology-Through-Problems-II-Part{p}-v1.md", bs,
           [f"Topology-Through-Problems-II-Solutions-{b}-v1.md" for b in bs]); code += 1
final(f"II-{code}", "II", [f"Topology-Through-Problems-II-Part{p}-v1.md" for p in range(1, 5)],
      [f"Topology-Through-Problems-II-Solutions-{b}-v1.md" for b, _, _ in batches], [f"`{L['I']}` (final; for the imports table)"])

head = open("shared/tools/prompts_head.md", encoding="utf-8").read()
body = head + "\n## 2. Volume I: General Topology\n\n" + "\n".join(blocks[:partI_end]) + \
       "\n## 3. Volume II: Algebraic Topology\n\nVolume II can run in parallel with Volume I. Its chapter agents only need Volume I's ledger for the exact statements of imported results, and its final assembly needs Volume I's confirmed numbers.\n\n" + "\n".join(blocks[partI_end:])
open("shared/Topology-Through-Problems-Agent-Prompts-v1.md", "w", encoding="utf-8").write(body)
print(len(blocks), "sessions;", partI_end, "in Volume I")
