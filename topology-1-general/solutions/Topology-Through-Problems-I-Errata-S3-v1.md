# *Topology Through Problems I*: errata found by solutions batch S3 (Chapters 7–8) (v1)

*Every problem of Chapters 7–8 (7.1–7.10, 8.1–8.8, the Bridges before 7.3 and 8.6, Exits 7 and 8) was worked in full against* `parts/Topology-Through-Problems-I-Part1-2-v1.md`*. Every statement is true as stated, every guided step works, and no star rating is clearly off. The only item is a missing choice tag. No solution in batch S3 depends on an erratum.*

| # | Location | Problem | Proposed fix | Changes the statement? | Confidence | Solution affected? |
|---|---|---|---|---|---|---|
| S3-1 | 8.8, lead paragraph ("Let $\mathcal U$ be a nonprincipal ultrafilter on $\mathbb N$ (8.3(b))") | Parts (a)–(d) use a nonprincipal ultrafilter, which exists only through the ultrafilter lemma (8.3(b), Zorn), but only (e) carries a choice tag. The book's convention is to flag every use of choice, and comparable places are tagged (9.10(b): *(Choice: Zorn, through 9.7.)*; 8.4(b)–(e)). | Append to the lead: "*(Choice: Zorn, through 8.3(b), for the existence of $\mathcal U$.)*" Add "8.8 (lead)" to the row "8.4(b)–(e), 8.5(b), 8.6(a), 8.8(e) — Zorn, through 8.3" of the ledger's choice log. Optionally the same remark for 8.7(b), which is a conditional statement and needs no tag. | No (a tag only; the mathematics is unchanged) | worth a second look (a convention question: the lead *assumes* $\mathcal U$, so the author may prefer to tag only where an ultrafilter is constructed) | No. The S3 entry for 8.8 already notes the dependence on 8.3(b). |

**Not errata, but recorded for the orchestrator.**

- **7.3(e)** is true as stated, but the *Nets and Filters* companion's solution of it was incomplete: it showed only that Kelley and Aarnes–Andenæs subnets agree up to tail filters, not that every refinement is realized by a Willard subnet. The S3 entry supplies the Willard realization (index by pairs $(B,e)$ with $B\in\mathcal G$, $x_e\in B$, ordered by $B'\subseteq B$ and $e\le e'$), as session I-2's notes anticipated. The book text needs no change.
