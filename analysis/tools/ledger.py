"""Generate the initial ledger of an analysis book from its outline.

Run from the repository root, once per book:
    python3 analysis/tools/ledger.py OUTLINE.md ROMAN OUT.md
Ledgers are generated once and then maintained by the sessions themselves;
do not regenerate a ledger that sessions have already updated.
"""
import re, sys

outline, roman, out = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(outline, encoding="utf-8").read()
TITLES = {"I": "Metric Spaces and Measure", "II": "Complex Analysis",
          "III": "Functional Analysis and Fourier Analysis", "IV": "Where the Analyses Meet"}

def section(n):
    m = re.search(rf'^## {n}\. .*?$(.*?)(?=^## \d+\. |\Z)', s, re.M | re.S)
    return m.group(1) if m else ""

# --- problem register --------------------------------------------------------
rows = []
for m in re.finditer(r'^- \*\*((?:\d+\.\d+)|T\d) \[([^\]]+)\] (★+)\*\*', s, re.M):
    rows.append((m.group(1), m.group(2), m.group(3)))
for m in re.finditer(r'^- \*\*Prerequisite problem: (.+?) \((Challenge )?(★+)\)\.\*\*', s, re.M):
    rows.append(("prep", "Prerequisite: " + m.group(1), m.group(3)))

def key(r):
    n = r[0]
    if n.startswith("T"): return (0, int(n[1:]))
    if n == "prep": return (999, 0)
    a, b = n.split("."); return (int(a), int(b))
rows.sort(key=key)
chapters = sorted({key(r)[0] for r in rows if key(r)[0] != 999})

# --- imports (section 7 tables) and exports (section 8 table) ----------------
imports = []
for line in section(7).splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if line.startswith("|") and len(cells) == 4 and not set(line) <= set("|- ") \
            and cells[0] not in ("Import", "Road") and not cells[0].startswith("R"):
        imports.append(cells)
exports = []
for line in section(8).splitlines():
    m = re.match(r'^\| ((?:I|II|III)-E\d+ [^|]+)\| ([^|]+)\| ([^|]+)\|', line)
    if m: exports.append(tuple(x.strip() for x in m.groups()))

L = [f"# *Analysis Through Problems {roman}: {TITLES[roman]}*: ledger (v1)", "",
     "*The shared memory between agent sessions. Every drafting, editing and errata agent reads this file first and returns an updated copy before finishing. Solutions agents read it but do not return it. Keep the file name; the updated copy replaces the previous one. Do not delete rows: mark them as moved or removed, with a reason.*", "",
     "**Last updated by:** (session code, date)", "",
     "## 1. Status by chapter", "",
     "| Chapter | Drafted | Edited (part pass) | Solutions written | Errata applied |",
     "|---|---|---|---|---|"]
for c in chapters:
    L.append(f"| {'Toolkit' if c == 0 else c} | | | | |")
L += ["", "## 2. Problem register", "",
      "Pre-filled from the outline with status *planned*. Prerequisite problems appear at the end; move each to its place when drafted. Status values: planned, drafted, edited, reviewed.", "",
      "| Number | Anchor | Label: title | ★ | One-line statement | Status |",
      "|---|---|---|---|---|---|"]
for n, t, st in rows:
    anc = "" if n == "prep" else (f"toolkit-t{n[1:]}" if n.startswith("T") else "problem-" + n.replace(".", "-"))
    L.append(f"| {n} | {anc} | {t} | {st} | | planned |")

L += ["", "## 3. Imports", "",
      "Provisional numbers come from the outline (section 7). When the source's exports table is published in the repository (`…-Exports-v1.md`), an editor fills in the confirmed number and updates every citation in the book.", "",
      "| Import | Statement (short) | Provisional | Confirmed | Used in |",
      "|---|---|---|---|---|"]
for a, b, c, d in imports:
    L.append(f"| {a} | {b} | {c} | | {d} |")

nxt = 4
if exports:
    L += ["", f"## {nxt}. Exports (to the later analysis books)", "",
          f"Confirmed by the part editors and published in `Analysis-{roman}-Exports-v1.md`. Once published, numbers stay stable.", "",
          "| Export | Provisional location (outline) | Confirmed problem number | Confirmed by | Consumed by |",
          "|---|---|---|---|---|"]
    for e, loc, cons in exports:
        L.append(f"| {e} | {loc} | | | {cons} |")
    nxt += 1

extra = []
if roman == "IV":
    extra = ["", "**Note on numbering.** Topology II's outline lists the consumer of E21 (Brouwer) as \"IV.19E\", the earlier label of the fixed-point capstone. It is now Chapter 23."]
L += extra
for i, (h, cols) in enumerate([
    ("Definitions register", "| Term | Defined in | Notes |\n|---|---|---|"),
    ("Notation register", "| Symbol | Meaning | First used |\n|---|---|---|"),
    ("Forward references", "| Promise (text) | Made in | To be delivered in | Delivered? |\n|---|---|---|---|"),
    ("Choice log", "| Problem | Form of choice (Zorn, well-ordering, dependent or countable choice) |\n|---|---|"),
    ("Cited theorems", "| Theorem | Used in | Reference |\n|---|---|---|"),
    ("Changes to the outline", "| Session | Change | Reason |\n|---|---|---|"),
    ("Concordance (only if numbers moved after editing)", "| Previous | Now | Reason |\n|---|---|---|"),
    ("Errata log", "| Erratum | Found by | Decision | Fixed in | Statement changed? |\n|---|---|---|---|---|"),
    ("Open questions for the author", "| Question | Raised by | Answer |\n|---|---|---|"),
]):
    L += ["", f"## {nxt+i}. {h}", "", cols]
L.append("")
open(out, "w", encoding="utf-8").write("\n".join(L))
print(roman, len(rows), "rows,", len(imports), "imports,", len(exports), "exports, chapters", chapters)
