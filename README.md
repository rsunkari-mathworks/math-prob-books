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

Suggested runs, in order. Volume I, Volume II and the category theory review can run in parallel chats.

| Run | [SESSIONS] |
|---|---|
| Volume I, Parts I–II | `sessions I-1 to I-3 of shared/Topology-Through-Problems-Agent-Prompts-v1.md` |
| Volume I, Part III | `sessions I-4 to I-10` |
| Volume I, solutions | `sessions I-11 to I-16 (batches may run in parallel)` |
| Volume I, errata and assembly | `sessions I-17 to I-19` |
| Volume II, Part I | `sessions II-1 to II-7` |
| Volume II, Parts II–IV | `sessions II-8 to II-13`, then `II-14 to II-18`, then `II-19 to II-24` (one run each) |
| Volume II, solutions, errata and assembly | `sessions II-25 to II-34`, then `II-35 to II-39` |
| Category theory review | `reviews R1–R6 of category-theory/Category-Theory-Through-Problems-Review-Prompts-v3.md, in parallel`, then `sessions A and B` (then C if needed) |
| Analysis Book I, Part A | `sessions AI-1 to AI-3 of analysis/Analysis-Agent-Prompts-v1.md` (can start now) |
| Analysis Book I, Part B | `sessions AI-4 to AI-8 of analysis/Analysis-Agent-Prompts-v1.md` |
| Analysis Book I, solutions, errata and assembly | `sessions AI-9 to AI-11 of analysis/Analysis-Agent-Prompts-v1.md (batches may run in parallel)`, then `AI-12 to AI-14` |
| Analysis Book II, Part C | `sessions AII-1 to AII-3 of analysis/Analysis-Agent-Prompts-v1.md` (after AI-3; can run alongside Book I, Part B) |
| Analysis Book II, Part D | `sessions AII-4 to AII-7 of analysis/Analysis-Agent-Prompts-v1.md` |
| Analysis Book II, solutions, errata and assembly | `sessions AII-8 to AII-9 of analysis/Analysis-Agent-Prompts-v1.md (in parallel)`, then `AII-10 to AII-12` |
| Analysis Book III, Part E | `sessions AIII-1 to AIII-5 of analysis/Analysis-Agent-Prompts-v1.md` (after AI-8 and AII-3) |
| Analysis Book III, Part F | `sessions AIII-6 to AIII-9 of analysis/Analysis-Agent-Prompts-v1.md` (after AII-7) |
| Analysis Book III, solutions, errata and assembly | `sessions AIII-10 to AIII-12 of analysis/Analysis-Agent-Prompts-v1.md (in parallel)`, then `AIII-13 to AIII-15` |
| Analysis Book IV, Part G | `sessions AIV-1 to AIV-5 of analysis/Analysis-Agent-Prompts-v1.md` (after AII-7 and AIII-9) |
| Analysis Book IV, Part H | `sessions AIV-6 to AIV-10 of analysis/Analysis-Agent-Prompts-v1.md` |
| Analysis Book IV, solutions, errata and assembly | `sessions AIV-11 to AIV-14 of analysis/Analysis-Agent-Prompts-v1.md (in parallel)`, then `AIV-15 to AIV-17` |

**At each checkpoint, read what the orchestrator sends you** (the edited part and the editor's report) and answer any open questions before starting the next run. You are the final reviewer.

## Sources supplied by the author

- `sources/nets-and-filters-v2.md` and its companion `sources/nets-and-filters-companion-v2.md` (used by the Volume I solutions run).

## Regenerating the prompt files

If an outline changes, regenerate the topology prompts from the repository root with `python3 shared/tools/prompts.py`. Ledgers are generated once, by `shared/tools/ledger.py`, and are then maintained by the sessions themselves; do not regenerate a ledger that sessions have already updated.
