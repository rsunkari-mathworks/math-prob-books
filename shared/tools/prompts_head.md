# *Topology Through Problems*: agent prompts and attachment lists (v1)

*One block per agent session, in running order. For each session, start a new conversation, attach the files listed, paste the text in the box, and save what comes back. Volumes I and II can run in parallel.*

## 1. How to run the pipeline

**Keep one working folder** with the latest copy of every file. When an agent returns an updated file with the same name, such as the ledger or an exports table, the new copy replaces the old one. The ledger is how sessions talk to each other: **always attach the latest ledger**.

**The order matters within a volume.** Each chapter agent builds on the previous chapter and the ledger. Run the sessions of a volume in the order given. Sessions in different volumes don't depend on each other, apart from the two places noted in section 3.

**Session types:**

| Type | What it does | Writes solutions? |
|---|---|---|
| Chapter (or part) drafting | Drafts the problems; updates the ledger; lists what the solutions need | No |
| Editor | Makes a whole part consistent; checks the mathematics; confirms export numbers | No |
| Solutions | Writes hints and condensed solutions; records errata instead of hiding them | Yes |
| Errata | Verifies errata and fixes the book and solutions consistently, without renumbering | Only to keep solutions in line with fixes |
| Final assembly | Front and back matter, concatenation, exports table, PDFs, checks | No |

**Session counts.** Volume I has 19 sessions and Volume II has 39. That's a lot, but each session gets a job small enough to do thoroughly, which is the point.

**If an agent asks a question:** answer it. If the answer is a decision about the book, ask the agent to record it in the ledger's "Open questions" table with your answer.

**If a session's output looks thin**, for example missing bridges, bare "prove X" statements, or no worked examples: rerun it, and add the sentence "Depth matters more than speed; take the space you need."

**Files you start with (attach as listed):**

| File | What it is |
|---|---|
| `Topology-Through-Problems-I-General-Topology-Outline-v2.md` | Volume I plan and standing instructions (section 9) |
| `Topology-Through-Problems-II-Algebraic-Topology-Outline-v1.md` | Volume II plan |
| `Topology-Through-Problems-I-Ledger-v1.md`, `Topology-Through-Problems-II-Ledger-v1.md` | The shared ledgers, pre-filled |
| `Category-Theory-Through-Problems-Style-Guide-v3.md` | The house style |
| `Topology-Book-Requirements-from-Analysis-Series-v1.md` | What the analysis books need (exports E1–E22) |
| `nets-and-filters-v2.md` | Source for Part II of Volume I |
| your *Nets and Filters* hints-and-solutions companion | Used by Volume I solutions batches S2–S4 |
| `Category-Theory-Through-Problems-v3.md` | Optional, for cross-references; large, so attach it only where listed |

**Message for the analysis agent** (send it before the analysis books cite topology numbers):

```text
The topology book is now two volumes. Volume I (General Topology) owns exports E1–E15, and Volume II (Algebraic Topology) owns E16–E22. Exports tables will be published as Topology-I-Exports-v1.md (first version, with the full Nets and Filters old → new numbering map and E11–E13, after Volume I, Parts I–II are edited; extended with the rest of E1–E15 after Part III is edited) and Topology-II-Exports-v1.md (E16–E20 after Volume II, Part I is edited; E21–E22 after Part II). The provisional locations are in section 8 of each outline. Please cite "Topology I" and "Topology II" with problem numbers, and treat numbers as provisional until the exports tables are published.
```
