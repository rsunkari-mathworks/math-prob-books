# Start messages for the orchestrator chats

*One message per new chat. Open a new Claude chat (with Opus 5.5 selected), paste the message, and let it run. It stops at a checkpoint and reports to you. Review what it sends, answer its questions, then close the chat and start the next one. Chats 1, 5 and 11 can start now, in parallel.*

| Chat | Work | Start |
|---|---|---|
| 1 | Volume I, Parts I–II | Now |
| 2 | Volume I, Part III | After you've reviewed chat 1 |
| 3 | Volume I, solutions | After chat 2; first upload your Nets and Filters solutions companion into the `sources/` folder on GitHub |
| 4 | Volume I, errata and final assembly | After chat 3 |
| 5 | Volume II, Part I | Now (independent of Volume I) |
| 6 | Volume II, Part II | After you've reviewed chat 5 |
| 7 | Volume II, Part III | After chat 6 |
| 8 | Volume II, Part IV | After chat 7 |
| 9 | Volume II, solutions | After chat 8 |
| 10 | Volume II, errata and final assembly | After chat 9; Volume I's final assembly (chat 4) should be done first, because Volume II imports its numbers |
| 11 | Category theory: independent review and fixes | Now |
| 12 | Category theory: final consistency check (optional) | After chat 11, only if it reported errata from the solutions agent |

## Chat 1: Volume I, Parts I–II

**Start:** Now.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-1 to I-3 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 2: Volume I, Part III

**Start:** After you've reviewed chat 1.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-4 to I-10 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 3: Volume I, solutions

**Start:** After chat 2; first upload your Nets and Filters solutions companion into the `sources/` folder on GitHub.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-11 to I-16 of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 4: Volume I, errata and final assembly

**Start:** After chat 3.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-17 to I-19 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 5: Volume II, Part I

**Start:** Now (independent of Volume I).

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-1 to II-7 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 6: Volume II, Part II

**Start:** After you've reviewed chat 5.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-8 to II-13 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 7: Volume II, Part III

**Start:** After chat 6.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-14 to II-18 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 8: Volume II, Part IV

**Start:** After chat 7.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-19 to II-24 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 9: Volume II, solutions

**Start:** After chat 8.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-25 to II-34 of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 10: Volume II, errata and final assembly

**Start:** After chat 9; Volume I's final assembly (chat 4) should be done first, because Volume II imports its numbers.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-35 to II-39 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 11: Category theory: independent review and fixes

**Start:** Now.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run reviews R1–R6 of category-theory/Category-Theory-Through-Problems-Review-Prompts-v3.md in parallel (fill in each reviewer's chunk from the table in that file), then session A, then session B, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 12: Category theory: final consistency check (optional)

**Start:** After chat 11, only if it reported errata from the solutions agent.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session C of category-theory/Category-Theory-Through-Problems-Review-Prompts-v3.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## At each checkpoint

1. Read the main file the orchestrator sends (the edited part, the exports table, or the review files) and its report.
2. Answer any open questions in the chat. The orchestrator records your answers in the ledger.
3. If something needs changing, say so in the same chat before closing it.
4. Close the chat and start the next one from this file.
