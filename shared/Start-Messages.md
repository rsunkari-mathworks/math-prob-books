# Start messages for the orchestrator chats

*One message per new chat. Open a new Claude chat (with Opus 5.5 selected), paste the message, and let it run. It stops at a checkpoint and reports to you. Review what it sends, answer its questions, then close the chat and start the next one. Chats 1, 6 and 15 can start now, in parallel.*

*Rhythm: each part is drafted and edited, then its solutions are written and its errata fixed, before the next part starts. Solutions agents work every problem, so errors are caught before later chapters build on them, and export numbers are checked before the analysis books rely on them.*

| Chat | Work | Start |
|---|---|---|
| 1 | Volume I, Parts I–II: draft and edit | Now |
| 2 | Volume I, Parts I–II: solutions and errata | After you've reviewed chat 1 |
| 3 | Volume I, Part III: draft and edit | After chat 2 |
| 4 | Volume I, Part III: solutions and errata | After chat 3 |
| 5 | Volume I: final assembly | After chat 4 |
| 6 | Volume II, Part I: draft and edit | Now (independent of Volume I) |
| 7 | Volume II, Part I: solutions and errata | After chat 6 |
| 8 | Volume II, Part II: draft and edit | After chat 7 |
| 9 | Volume II, Part II: solutions and errata | After chat 8 |
| 10 | Volume II, Part III: draft and edit | After chat 9 |
| 11 | Volume II, Part III: solutions and errata | After chat 10 |
| 12 | Volume II, Part IV: draft and edit | After chat 11 |
| 13 | Volume II, Part IV: solutions and errata | After chat 12 |
| 14 | Volume II: final assembly | After chat 13 and after Volume I's final assembly (chat 5), because Volume II imports its numbers |
| 15 | Category theory: independent review and fixes | Now |
| 16 | Category theory: final consistency check (optional) | After chat 15, only if it reported errata from the solutions agent |

## Chat 1: Volume I, Parts I–II: draft and edit

**Start:** Now.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-1 to I-3 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 2: Volume I, Parts I–II: solutions and errata

**Start:** After you've reviewed chat 1.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-11, I-12, I-13 and I-14, then session I-17, of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel; the errata session runs after all of them), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 3: Volume I, Part III: draft and edit

**Start:** After chat 2.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-4 to I-10 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 4: Volume I, Part III: solutions and errata

**Start:** After chat 3.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions I-15 and I-16, then session I-18, of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel; the errata session runs after all of them), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 5: Volume I: final assembly

**Start:** After chat 4.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session I-19 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 6: Volume II, Part I: draft and edit

**Start:** Now (independent of Volume I).

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-1 to II-7 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 7: Volume II, Part I: solutions and errata

**Start:** After chat 6.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-25, II-26, II-27 and II-28, then session II-35, of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel; the errata session runs after all of them), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 8: Volume II, Part II: draft and edit

**Start:** After chat 7.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-8 to II-13 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 9: Volume II, Part II: solutions and errata

**Start:** After chat 8.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-29 and II-30, then session II-36, of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel; the errata session runs after all of them), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 10: Volume II, Part III: draft and edit

**Start:** After chat 9.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-14 to II-18 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 11: Volume II, Part III: solutions and errata

**Start:** After chat 10.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-31 and II-32, then session II-37, of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel; the errata session runs after all of them), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 12: Volume II, Part IV: draft and edit

**Start:** After chat 11.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-19 to II-24 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 13: Volume II, Part IV: solutions and errata

**Start:** After chat 12.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions II-33 and II-34, then session II-38, of shared/Topology-Through-Problems-Agent-Prompts-v1.md (the solutions batches may run in parallel; the errata session runs after all of them), exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 14: Volume II: final assembly

**Start:** After chat 13 and after Volume I's final assembly (chat 5), because Volume II imports its numbers.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session II-39 of shared/Topology-Through-Problems-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 15: Category theory: independent review and fixes

**Start:** Now.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run reviews R1–R6 of category-theory/Category-Theory-Through-Problems-Review-Prompts-v3.md in parallel (fill in each reviewer's chunk from the table in that file), then session A, then session B, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat 16: Category theory: final consistency check (optional)

**Start:** After chat 15, only if it reported errata from the solutions agent.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session C of category-theory/Category-Theory-Through-Problems-Review-Prompts-v3.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## At each checkpoint

1. Read the main file the orchestrator sends (the edited part, the errata report, the exports table, or the review files) and its report.
2. Answer any open questions in the chat. The orchestrator records your answers in the ledger.
3. If something needs changing, say so in the same chat before closing it.
4. Close the chat and start the next one from this file.

**Export numbers** count as final for the analysis books once the errata pass of their part is done (chats 2 and 4 for Volume I; 7 and 9 for Volume II). Before that they are provisional.
