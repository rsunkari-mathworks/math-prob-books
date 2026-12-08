import re, sys, subprocess

src, mode, out_md = sys.argv[1], sys.argv[2], sys.argv[3]   # mode: book | workbook
lines = open(src, encoding="utf-8").read().split("\n")

# 1. anchors -> pandoc spans
lines = [re.sub(r'^<a id="([^"]+)"></a>\s*$', r'[]{#\1}', l) for l in lines]

# 3. drop title line and manual Contents; promote intro sections
out, skip = [], False
for i, l in enumerate(lines):
    if i == 0 and l.startswith("# "):
        continue
    if l.startswith("## Contents"):
        skip = True
        continue
    if skip:
        if l.startswith("[]{#chapter-0}") or l.startswith("# "):
            skip = False
        else:
            continue
    if l in ("## Introduction", "## How to use this book", "## Reading routes"):
        l = l[1:]
    elif l.startswith("### ") and not skip:
        pass
    out.append(l)
lines = out

# demote: within the Introduction (before first chapter anchor), ### -> ##
res, in_front = [], True
for l in lines:
    if l.startswith("[]{#chapter-0}"):
        in_front = False
    if in_front and l.startswith("### "):
        l = l[1:]
    res.append(l)
lines = res

# 2. blank line before a list that follows a paragraph
res = []
for l in lines:
    if l.startswith("- ") and res and res[-1].strip() and not res[-1].startswith(("- ", "  ")):
        res.append("")
    res.append(l)
lines = res

def is_anchor(l): return l.startswith("[]{#")

if mode == "book":
    out = []
    for l in lines:
        if l.startswith("## "):
            j = len(out) - 1
            while j >= 0 and (not out[j].strip() or is_anchor(out[j])): j -= 1
            if j >= 0 and not out[j].startswith("# "):
                k = len(out)
                while k > 0 and (not out[k-1].strip() or is_anchor(out[k-1])): k -= 1
                out[k:k] = ["", "\\clearpage", ""]
        out.append(l)
    lines = out
else:  # workbook
    starts = re.compile(r'^\*\*(Problem \d+\.\d+|Toolkit problem|Prerequisite problem|Exit)')
    out, inprob = [], False
    for l in lines:
        boundary = is_anchor(l) or l.startswith("#") or (l.startswith("**") and not l.startswith("- "))
        if inprob and boundary:
            # close the open problem block
            k = len(out)
            while k > 0 and (not out[k-1].strip() or is_anchor(out[k-1])): k -= 1
            out[k:k] = ["", "\\workspace", "", "\\newpage", ""]
            inprob = False
        if starts.match(l):
            k = len(out)
            while k > 0 and (not out[k-1].strip() or is_anchor(out[k-1])): k -= 1
            out[k:k] = ["", "\\newpage", ""]
            inprob = True
        out.append(l)
    if inprob:
        out += ["", "\\workspace", ""]
    lines = out

open(out_md, "w", encoding="utf-8").write("\n".join(lines))
