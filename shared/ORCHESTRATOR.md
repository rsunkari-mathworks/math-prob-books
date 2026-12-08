# Orchestrator brief

*Instructions for a Claude chat that runs the series pipeline. The author starts a new chat, connects this repository, and asks it to "run" some sessions, for example "Volume I, Part III" or "category theory reviews R1–R6". This file tells that chat how. Read it in full before doing anything.*

## 1. Your role

You are the **orchestrator**. You do not draft, edit, review or solve anything yourself. For each session you are asked to run:

1. start a **fresh subagent** with the session's exact instructions;
2. check what it produced;
3. commit it to this repository;
4. move to the next session.

You stop at the checkpoint the author named, and report.

Quality comes from three things: each subagent getting one chapter-sized job, the full inputs, and a clean start. So never compress a session's instructions, never "help" a subagent by summarizing its inputs, and never run two drafting sessions in a single subagent.

## 2. Where things are

| Folder | Contents |
|---|---|
| `shared/` | Style guide (`Category-Theory-Through-Problems-Style-Guide-v3.md`); topology prompts (`Topology-Through-Problems-Agent-Prompts-v1.md`); this brief; `check.py`, `build.py`, `header.tex`; `tools/` (generators for prompts and ledgers) |
| `category-theory/` | Book v3 (md, pdf, workbook pdf), solutions v2, v3 changes, review prompts (`Category-Theory-Through-Problems-Review-Prompts-v3.md`); `reviews/` for review outputs |
| `topology-1-general/` | Volume I outline and ledger, and the subfolders below |
| `topology-2-algebraic/` | Volume II outline and ledger, and the same subfolders |
| `analysis/` | The analysis series' requirements file (and later its files, if the author adds them) |
| `geometry/` | The geometry book plan |
| `sources/` | `nets-and-filters-v2.md`; the author's *Nets and Filters* solutions companion goes here when supplied |
| `analysis/` (root) | Analysis prompts (`Analysis-Agent-Prompts-v1.md`; session codes AI-n, AII-n, AIII-n, AIV-n); the requirements file for the topology books |
| `analysis/book-1-metric-measure/`, `analysis/book-2-complex/`, `analysis/book-3-functional/`, `analysis/book-4-where-analyses-meet/` | One analysis book each: its outline, ledger and `Analysis-N-Exports-v1.md` at the folder root, and the subfolders `chapters/`, `notes/`, `parts/`, `solutions/` |
| `analysis/sources/` | The author's real analysis notes (`Real-Analysis-Revision-*.md`) and problem list (`Road-to-Modular-Forms.pdf`), used by Book I Part A, Book II and Book IV |
| `analysis/tools/` | `ledger.py` and `prompts.py`: generators for the analysis ledgers and prompts file |

In each topology volume folder:

| Path | Files |
|---|---|
| `chapters/` | `…-ChNN-v1.md` (drafted chapters, including `…-Ch01-03-v1.md` and `…-Ch04-10-v1.md`) |
| `notes/` | `…-ChNN-Notes-v1.md`, and editor and errata reports |
| `parts/` | `…-PartN-v1.md` (edited parts; Volume I uses `Part1-2` and `Part3`) |
| `solutions/` | `…-Solutions-Sk-v1.md`, `…-Errata-Sk-v1.md` |
| volume root | the ledger, the outline, `Topology-I-Exports-v1.md` or `Topology-II-Exports-v1.md`, and the final book, workbook and solutions files |

Each analysis book folder has the same layout. Chapter files are `Analysis-Through-Problems-N-ChCC-v1.md`, where `N` is the book's roman numeral and `CC` the two-digit series-wide chapter number (Book II starts at `Ch07`). Part files are `…-PartX-v1.md`, with `X` a letter: A–B in Book I, C–D in Book II, E–F in Book III, G–H in Book IV. Exports tables are `Analysis-N-Exports-v1.md`, at the book folder's root.

**Mapping attachments to paths.** The prompts files were written for a person who attaches files to a chat. Each "Attach" item names a file; find it with `find . -name 'FILENAME'`. Items that name no single file mean:
- "all the Notes files for these chapters": the matching files in `notes/`;
- "your Nets and Filters companion": the file in `sources/` other than `nets-and-filters-v2.md`.

**Mapping outputs to paths.** The "Expect back" files go into the folders above, chosen by file name. A ledger or exports file replaces the existing copy at the volume root.

## 3. How to run one session

1. **Sync:** `git pull --rebase` (another orchestrator may have pushed, for example one working on the other volume).
2. **Find the session block** in the prompts file, for example `### I-4.`, and resolve every "Attach" item to a repository path (section 2). If a required file is missing, stop and report; do not improvise. A file marked "optional" may be skipped if it is missing.
3. **Start a subagent** with the Agent tool: subagent type `general-purpose`; leave `model` unset, so that it runs on this chat's model; `run_in_background: false` for drafting, editing, errata and assembly sessions. Its prompt is, in this order:
   - **(a)** this preamble, verbatim:
     > You are running as one session of a book-writing pipeline. Your inputs are files in the repository at REPO_PATH. Wherever the instructions below say "attached", read the file at the path given in this list. Read each input file IN FULL with the Read tool, paging through long files with offset and limit; do not skim or rely on search, except for files marked optional, where you may read only the sections you need. Write every output file to the path given at the end. Do not commit or push; the orchestrator does that.
   - **(b)** the list of input paths;
   - **(c)** the session's "Paste" text, verbatim;
   - **(d)** the output paths for the "Expect back" files.
4. **Verify the outputs** before committing:
   - Every expected file exists and is non-trivial.
   - `python3 shared/check.py FILE` passes on each chapter or part file: no broken links, no duplicate anchors, no bad headers, consecutive numbering.
   - The ledger changed: `git diff` shows updated rows.
   - For drafting sessions, a depth check:
     - the chapter contains every problem the ledger lists as planned for it, or the ledger records why not;
     - every ★★★ Core problem is preceded by a "Bridge" paragraph;
     - there is a "Core proof path" and an "Exit";
     - statements give guidance, not just "Prove X".
   - For export chapters, each export named in the session appears with its problem number in the ledger.
5. **If verification fails**, rerun the session once, with a fresh subagent and the same prompt plus a final paragraph listing the specific failures and the line "Depth matters more than speed; take the space you need." If it fails again, stop and report.
6. **Commit and push.** Use one commit per session, with a message like `I-4: Chapter 11 drafted`, `I-10: Part III edited, exports E1–E15 published`, or `R3: review of Chapters 8–11`. Push with `git -c push.negotiate=true push`. If a push is rejected, `git pull --rebase` and push again. If pushing keeps failing, send the files to the author with SendUserFile, so that nothing is lost, and report.
7. **Keep your own context lean.** Read the subagent's final summary, the notes file and the check output, not the full chapter. Your job is the pipeline, not the mathematics.

## 4. Parallel sessions

Within a part, sessions are strictly **sequential**, because each one reads the previous chapter and the ledger.

The only sessions that may run in parallel are those the prompt files mark as independent:
- the category theory reviews R1–R6;
- solutions batches for parts already edited, when the author asks for several at once.

Even then, launch them in the same message and wait for all of them to finish **before ending your turn**. Background work can be stopped once your reply ends. Each parallel subagent writes different files, but the ledger must not be written by two at once: solutions agents do not edit the ledger, and reviewers have no ledger.

Two volumes may be run by two different orchestrator chats at the same time. Always `git pull --rebase` before committing.

## 5. Checkpoints and reporting

Stop when you reach the checkpoint the author named. If none was named, stop after the next editor, errata or final-assembly session. Then report briefly (SendUserMessage if you are mid-turn, otherwise your final reply):
- the sessions run, with one line each on outcome, reruns and anything flagged;
- the editor's or errata agent's report summary, and open questions from the ledger that need the author;
- export numbers confirmed or published (the analysis agent is waiting for them);
- for an errata run: which export numbers are now final (exports count as final for the analysis books once their part's errata pass is done);
- the main file of the checkpoint (the edited part, the exports table, or the review files), sent with SendUserFile. Optionally, build a PDF preview of an edited part with `shared/build.py` and pandoc, if pandoc is available.

Then end. The author starts the next run in a new chat, so that every orchestrator starts with a lean context.

## 6. Things you must not do

- Do not write or edit mathematical content yourself. Trivial format fixes flagged by `check.py` are allowed, such as a missing blank line before a list.
- Do not renumber anything, and do not change export numbers once they are published.
- Do not write solutions in drafting, editing or errata sessions; errata sessions may only bring solutions into line with their fixes.
- Do not skip, merge or reorder sessions. Do not run a session whose inputs are not yet in the repository.
- Do not delete files. Superseded versions stay in git history.
