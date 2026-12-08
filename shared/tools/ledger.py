import re, sys
outline, vol, out = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(outline, encoding="utf-8").read()

rows = []
for m in re.finditer(r'^- \*\*((?:\d+\.\d+)|T\d) \[([^\]]+)\] (★+)\*\*', s, re.M):
    rows.append((m.group(1), m.group(2), m.group(3)))
for m in re.finditer(r'^- \*\*Prerequisite problem: ([^*]+?)\s*\((Challenge )?(★+)\)\.\*\*', s, re.M):
    rows.append(("prep", "Prerequisite: " + m.group(1), m.group(3)))

# Part II rows from the Nets and Filters table (Volume I only)
if vol == "I":
    nf = {}
    for m in re.finditer(r'\| (\d)\.(\d+) \| ([^|]+) \| (★+) \|', s):
        p, q, title, st = int(m.group(1)), int(m.group(2)), m.group(3).strip(), m.group(4)
        nf[(p, q)] = (title, st)
    for (p, q), (title, st) in nf.items():
        rows.append((f"{p+3}.{q}", title + f" (NF {p}.{q})", st))
    rows += [("10.6", "the dictionary (NF E.1)", "★"), ("10.7", "the proof ledger (NF E.2)", "★★"),
             ("10.8", "nets are not redundant (NF E.3)", "★★")]

def key(r):
    n = r[0]
    if n.startswith("T"): return (0, int(n[1:]))
    if n == "prep": return (999, 0)
    a, b = n.split("."); return (int(a), int(b))
rows.sort(key=key)

exports = re.findall(r'^\| (E\d+ [^|]+)\| ([^|]+)\| ([^|]+)\|', s, re.M)

title = "Volume I: General Topology" if vol == "I" else "Volume II: Algebraic Topology"
L = [f"# *Topology Through Problems, {title}*: ledger (v1)", "",
     "*The shared memory between agent sessions. Every drafting, editing and errata agent reads this file first and returns an updated copy before finishing. Keep the file name; the updated copy replaces the previous one. Do not delete rows: mark them as moved or removed, with a reason.*", "",
     "**Last updated by:** (session name, date)", "",
     "## 1. Status by chapter", "",
     "| Chapter | Drafted | Edited (part pass) | Solutions written | Errata applied |",
     "|---|---|---|---|---|"]
chs = sorted({key(r)[0] for r in rows if key(r)[0] not in (999,)})
for c in chs:
    L.append(f"| {'Toolkit' if c == 0 else c} | | | | |")
L += ["", "## 2. Problem register", "",
      "Pre-filled from the outline with status *planned*. Prerequisite problems appear at the end; move each to its place when drafted. Status values: planned, drafted, edited, reviewed.", "",
      "| Number | Anchor | Label: title | ★ | One-line statement | Status |",
      "|---|---|---|---|---|---|"]
for n, t, st in rows:
    anc = "" if n == "prep" else (f"toolkit-t{n[1:]}" if n.startswith("T") else "problem-" + n.replace(".", "-"))
    L.append(f"| {n} | {anc} | {t} | {st} | | planned |")
L += ["", "## 3. Exports (to the analysis series)", "",
      "| Export | Provisional location (outline) | Confirmed problem number | Confirmed by | Consumed by |",
      "|---|---|---|---|---|"]
for e, loc, cons in exports:
    L.append(f"| {e.strip()} | {loc.strip()} | | | {cons.strip()} |")
if vol == "I":
    L += ["", "## 4. *Nets and Filters* numbering map", "",
          "NF Part $p$ (for $p=1,\\dots,7$) becomes Chapter $p+3$, same order. NF 0.1 → 2.2, 0.2 → 3.4, 0.3 → T2, 0.4 → T1, 0.5 → T3, 0.6 → 1.5; NF E.1–E.3 → 10.6–10.8. Record here any deviation made during conversion.", ""]
    nxt = 5
else:
    L += ["", "## 4. Imports from Volume I", "",
          "| Result | Volume I number (confirmed from the Volume I ledger) | Used in |",
          "|---|---|---|",
          "| Quotients and adjunction spaces | I.2.3, I.2.5 | 1.2 |",
          "| Compactness basics; Lebesgue numbers | I.3.4–3.6 | 3.2, 4.2, 7.4 prep |",
          "| Quotient recognition; finite cells | I.3.8–3.9 | 1.2–1.3 |",
          "| Quotients by closed relations | I.11.8 | 1.2 |",
          "| Partitions of unity | I.12.5 | 17.3 |",
          "| LCH spaces; compact-open topology and exponential law | I.13, I.14.3 | 1.4, 17.1 |", ""]
    nxt = 5
for i, (h, cols) in enumerate([
    ("Definitions register", "| Term | Defined in | Notes |\n|---|---|---|"),
    ("Notation register", "| Symbol | Meaning | First used |\n|---|---|---|"),
    ("Forward references", "| Promise (text) | Made in | To be delivered in | Delivered? |\n|---|---|---|---|"),
    ("Choice log", "| Problem | Form of choice (Zorn, well-ordering, dependent or countable choice) |\n|---|---|"),
    ("Changes to the outline", "| Session | Change | Reason |\n|---|---|---|"),
    ("Concordance (only if numbers moved after editing)", "| Previous | Now | Reason |\n|---|---|---|"),
    ("Errata log", "| Erratum | Found by | Fixed in | Statement changed? |\n|---|---|---|---|"),
    ("Open questions for the author", "| Question | Raised by | Answer |\n|---|---|---|"),
]):
    L += [f"## {nxt+i}. {h}", "", cols, ""]
open(out, "w", encoding="utf-8").write("\n".join(L))
print(vol, len(rows), "rows,", len(exports), "exports")
