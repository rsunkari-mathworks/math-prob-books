# Start messages for the analysis orchestrator chats

*One message per new chat, for the four analysis books. Open a new Claude chat (with Opus 5.5 selected), paste the message, and let it run. It stops at a checkpoint and reports to you. Review what it sends, answer its questions, then close the chat and start the next one.*

*The chats are numbered **A1–A20**, so they are not confused with the topology and category theory chats in `shared/Start-Messages.md`. Chat A1 can start now, in parallel with those.*

*Rhythm, as for the topology books: each part is drafted and edited, then its solutions are written and its errata fixed, before the next part of the same book starts. Solutions agents work every problem, so errors are caught before later chapters build on them, and export numbers are checked before later books rely on them.*

| Chat | Work | Start |
|---|---|---|
| A1 | Book I, Part A: draft and edit | Now (independent of the topology chats) |
| A2 | Book I, Part A: solutions and errata | After you've reviewed chat A1 |
| A3 | Book I, Part B: draft and edit | After chat A2 |
| A4 | Book I, Part B: solutions and errata | After chat A3 |
| A5 | Book I: final assembly | After chat A4 |
| A6 | Book II, Part C: draft and edit | After chat A2 (Book I, Part A's numbers are then final); it can run alongside chat A3 |
| A7 | Book II, Part C: solutions and errata | After chat A6 |
| A8 | Book II, Part D: draft and edit | After chat A7; best after chat A4 too, because Chapter 10 cites Book I, Part B |
| A9 | Book II, Part D: solutions and errata | After chat A8 |
| A10 | Book II: final assembly | After chats A9 and A5, because Book II imports Book I's numbers |
| A11 | Book III, Part E: draft and edit | After chats A4 and A7 (Book I complete; Book II, Part C final) |
| A12 | Book III, Part E: solutions and errata | After chat A11 |
| A13 | Book III, Part F: draft and edit | After chats A12 and A9 (Chapter 18 cites Book II, Part D) |
| A14 | Book III, Part F: solutions and errata | After chat A13 |
| A15 | Book III: final assembly | After chats A14, A5 and A10 |
| A16 | Book IV, Part G: draft and edit | After chats A9 and A14 (Books II and III final) |
| A17 | Book IV, Part G: solutions and errata | After chat A16 |
| A18 | Book IV, Part H: draft and edit | After chat A17 |
| A19 | Book IV, Part H: solutions and errata | After chat A18 |
| A20 | Book IV: final assembly | After chats A19, A10 and A15 |

## Chat A1: Book I, Part A: draft and edit

**Start:** Now (independent of the topology chats).

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AI-1 to AI-3 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A2: Book I, Part A: solutions and errata

**Start:** After you've reviewed chat A1.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AI-9, then session AI-12 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A3: Book I, Part B: draft and edit

**Start:** After chat A2.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AI-4 to AI-8 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A4: Book I, Part B: solutions and errata

**Start:** After chat A3.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AI-10 and AI-11, then session AI-13 (the solutions batches may run in parallel; the errata session runs after both) of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A5: Book I: final assembly

**Start:** After chat A4.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AI-14 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A6: Book II, Part C: draft and edit

**Start:** After chat A2 (Book I, Part A's numbers are then final); it can run alongside chat A3.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AII-1 to AII-3 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A7: Book II, Part C: solutions and errata

**Start:** After chat A6.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AII-8, then session AII-10 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A8: Book II, Part D: draft and edit

**Start:** After chat A7; best after chat A4 too, because Chapter 10 cites Book I, Part B.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AII-4 to AII-7 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A9: Book II, Part D: solutions and errata

**Start:** After chat A8.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AII-9, then session AII-11 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A10: Book II: final assembly

**Start:** After chats A9 and A5, because Book II imports Book I's numbers.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AII-12 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A11: Book III, Part E: draft and edit

**Start:** After chats A4 and A7 (Book I complete; Book II, Part C final).

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AIII-1 to AIII-5 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A12: Book III, Part E: solutions and errata

**Start:** After chat A11.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AIII-10 and AIII-11, then session AIII-13 (the solutions batches may run in parallel; the errata session runs after both) of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A13: Book III, Part F: draft and edit

**Start:** After chats A12 and A9 (Chapter 18 cites Book II, Part D).

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AIII-6 to AIII-9 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A14: Book III, Part F: solutions and errata

**Start:** After chat A13.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AIII-12, then session AIII-14 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A15: Book III: final assembly

**Start:** After chats A14, A5 and A10.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AIII-15 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A16: Book IV, Part G: draft and edit

**Start:** After chats A9 and A14 (Books II and III final).

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AIV-1 to AIV-5 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A17: Book IV, Part G: solutions and errata

**Start:** After chat A16.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AIV-11 and AIV-12, then session AIV-15 (the solutions batches may run in parallel; the errata session runs after both) of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A18: Book IV, Part H: draft and edit

**Start:** After chat A17.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AIV-6 to AIV-10 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A19: Book IV, Part H: solutions and errata

**Start:** After chat A18.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run sessions AIV-13 and AIV-14, then session AIV-16 (the solutions batches may run in parallel; the errata session runs after both) of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Chat A20: Book IV: final assembly

**Start:** After chats A19, A10 and A15.

```text
Connect my GitHub repository rsunkari-mathworks/math-prob-books (with push access) and clone it. Read README.md and shared/ORCHESTRATOR.md in full, then act as orchestrator: run session AIV-17 of analysis/Analysis-Agent-Prompts-v1.md, exactly as ORCHESTRATOR.md describes. Commit and push after each session, and stop at the checkpoint to report to me.
```

## Never run these at the same time

Two chats on the **same book** must not run together if both return its ledger: drafting, editor, errata and final-assembly sessions do. The table's start conditions already respect this. Chats on **different books** may overlap, as A3 and A6 do.

## At each checkpoint

1. Read the main file the orchestrator sends (the edited part, the errata report, or the exports table) and its report.
2. Answer any open questions in the chat. The orchestrator records your answers in the ledger.
3. If something needs changing, say so in the same chat before closing it.
4. Close the chat and start the next one from this file.

**Export numbers.** An analysis book's export numbers count as final for later books once the errata pass of their part is done:
- Book I: chats A2 and A4;
- Book II: chats A7 and A9;
- Book III: chats A12 and A14.

Before that they are provisional. **Topology numbers** become final with the topology chats' errata passes (`shared/Start-Messages.md`, chats 2 and 4 for Volume I, 7 and 9 for Volume II). Until then, the analysis sessions use the provisional numbers in their outlines and mark them so, and the analysis editors and final assembly replace them when the topology exports tables appear.
