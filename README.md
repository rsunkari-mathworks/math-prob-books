# Math problem books

A series of problem books by one author, written with Claude agents:

| Book | Folder | State |
|---|---|---|
| *Category Theory Through Problems* | `category-theory/` | Third edition (v3) done; independent review planned |
| *Topology Through Problems, Volume I: General Topology* | `topology-1-general/` | Outline, ledger and prompts ready; drafting not started |
| *Topology Through Problems, Volume II: Algebraic Topology* | `topology-2-algebraic/` | Outline, ledger and prompts ready; drafting not started |
| Geometry problem book | `geometry/` | Plan only |
| *Analysis Through Problems I: Metric Spaces and Measure* | `analysis/book-1-metric-measure/` | Outline, ledger and prompts ready; drafting not started |
| *Analysis Through Problems II: Complex Analysis* | `analysis/book-2-complex/` | Outline, ledger and prompts ready; starts after Book I, Part A is edited |
| *Analysis Through Problems III: Functional Analysis and Fourier Analysis* | `analysis/book-3-functional/` | Outline, ledger and prompts ready; starts after Book I and Book II, Part C |
| *Analysis Through Problems IV: Where the Analyses Meet* | `analysis/book-4-where-analyses-meet/` | Outline, ledger and prompts ready; starts after Books II and III |

Shared house style: `shared/Category-Theory-Through-Problems-Style-Guide-v3.md`.

## How the work is run

Each piece of work is a **session**: one fresh Claude agent with one chapter-sized job. The sessions are listed, with their exact instructions and inputs, in:

- `shared/Topology-Through-Problems-Agent-Prompts-v1.md`: the 58 sessions for both topology volumes;
- `category-theory/Category-Theory-Through-Problems-Review-Prompts-v3.md`: the independent review of the category theory book.

You don't run the sessions by hand. You start a new Claude chat, connect this repository, and ask it to act as **orchestrator** for a stretch of sessions. It follows `shared/ORCHESTRATOR.md`: it starts a fresh agent for each session, checks the output, commits it here, and stops at a checkpoint to report to you.

Each volume's **ledger** (`…-Ledger-v1.md`) is the memory between sessions: problem numbers, definitions, forward references, exports, changes and open questions.

## Starting a run (paste into a new Claude chat)

The ready-to-paste message for every run is in `shared/Start-Messages.md`. The general form is:

Use a new chat for each run, so every orchestrator starts with a lean context. Replace the bracketed part.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run [SESSIONS] exactly as ORCHESTRATOR.md describes, commit and push after each session, and stop at the checkpoint to report to me.
```

Suggested runs, in order, are in `shared/Start-Messages.md`: 16 chats with ready-to-paste messages. Each part is drafted and edited in one chat, and its solutions and errata are done in the next, before the following part starts. Volume I, Volume II and the category theory review can run in parallel chats.

**At each checkpoint, read what the orchestrator sends you** (the edited part and the editor's report) and answer any open questions before starting the next run. You are the final reviewer.

## Sources supplied by the author

- `sources/nets-and-filters-v2.md` and its companion `sources/nets-and-filters-companion-v2.md` (used by the Volume I solutions run).

## Regenerating the prompt files

If an outline changes, regenerate the topology prompts from the repository root with `python3 shared/tools/prompts.py`. Ledgers are generated once, by `shared/tools/ledger.py`, and are then maintained by the sessions themselves; do not regenerate a ledger that sessions have already updated.
