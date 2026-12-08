import re, sys
s = open(sys.argv[1], encoding="utf-8").read()
ids = re.findall(r'<a id="([^"]+)"></a>', s)
dups = {i for i in ids if ids.count(i) > 1}
links = set(re.findall(r'\]\(#([^)]+)\)', s))
print("anchors", len(ids), "dups", dups, "broken", sorted(links - set(ids)))
heads = re.findall(r'<a id="problem-(\d+)-(\d+)"></a>\s*\n\s*\*\*Problem (\d+)\.(\d+) \[[^\]]*\]([^\n]*)\*\*', s)
bad = [h for h in heads if (h[0], h[1]) != (h[2], h[3]) or '★' not in h[4]]
print("problem headers", len(heads), "bad", bad)
by = {}
for h in heads: by.setdefault(int(h[2]), []).append(int(h[3]))
for c, ns in sorted(by.items()):
    if ns != list(range(1, len(ns) + 1)): print("numbering gap in chapter", c, ns)
print("counts", {c: len(v) for c, v in sorted(by.items())})
