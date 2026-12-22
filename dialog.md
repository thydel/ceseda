<!-- markdown-toc-generate-toc -->
<!-- https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1036359 -->
<!--
mkdir -p tmp; echo '$table-of-contents$' > tmp/toc.md
< dialog.md pandoc -f gfm -t gfm --toc --toc-depth=6 --template tmp/toc.md --columns=196 | grep -v Table.of.Contents

date -Iminutes
-->

-   [Notes](#notes)
-   [Conventions](#conventions)
    -   [2026-12-22T21:31+01:00 THIS](#2026-12-22t21310100-this)
        -   [Me](#me)
        -   [You](#you)

# Notes

- This MD section are store newest first

# Deck

## 2026-12-22T22:56+01:00 THIS

### ME

- new task
- use ceseda-deck-001.json to generate first desk
- for recto change `.chemin` to `.chemin[3:]` (first 3 elts are common to all items)
- propose a way to map json ton two text only entry
- use basic CSV `"Line 1\nLine 2";"Line 1\nLine 2"`

### You

# Conventions

## 2026-12-22T21:31+01:00

### Me

1) TOC convention

- when a MD has a TOC and you add a section upgrade TOC

2) dialog.md files convention

- when getting input from dialog file always

 - read, analyze, comment (including critics and suggestion), propose
   implentation in dialog file

 - never act without asking approbation first

3) task covention

- a task is a set of action that result in a change on the repo
  (require a commit)

- always add a task for a request I made via web chat or a dialog file
  that make changes on the repo

- if the request has many items that can be seen as separate tasks
  make as many tasks as needed

- making new tasks always means

  - to also update the chagtp.md journal
  - to add a tag in the main makefile if appropriate
  - to add doc if needed

- generalize the precision you added for last to tasks (`(Make, sans LLM)`)

  - use `chatgpt` for task that only require you to make changes on repo
  - use `codex` when the task file has a prompt for codex to make changes on repo
  - use `user` when the user need to run a command (.e.g. make) to make changes on repo

- meta tasks are tasks

  - task about conventions and structure and evolution of filetree
    (stuff going in AGENTS.md) are metatask that are infered from
    requests

### You

**TL;DR:** Agreed. I propose a single meta-task to implement the
conventions, with distinct ownership for preparation and execution,
and no recursive tasks for routine bookkeeping.

1. TOC: keep the current Markdown/Pandoc convention. Update an existing
   TOC whenever its headings change, then run the local link checker.
   Do not add a TOC to every document by default.

2. Dialog: read the relevant newest section, analyze it, point out
   ambiguities or possible improvements, and write the proposal under
   You. Ask for approval before implementation, and respect the
   existing Git approval policy. Approval to write a proposal is not
   approval to implement it.

3. Tasks: register each distinct, repository-changing deliverable in
   tasks.md, with a linked task file, its owner, inputs, outputs,
   acceptance checks and dependencies as appropriate. Split preparation
   and production when different actors are responsible.
   Use (chatgpt), (codex) or (user) for the actor responsible for the
   task; optionally retain technical details such as Make or no LLM
   separately. Add a Make target when useful, not for documentation-only
   changes. Update chatgpt.md at meaningful task milestones.

4. Meta-tasks: add a dedicated section in tasks.md and use task IDs
   such as meta-conventions-001. Infer these from approved requests
   for changes to conventions, AGENTS.md or the file tree.
   Routine task bookkeeping, journal updates and dialog responses
   are part of the parent task or discussion; they do not themselves
   create a recursive chain of tasks.

**Implementation proposed, pending approval:** create
tasks/meta-conventions-001.md, revise AGENTS.md, classify the existing
task register by owner (without rewriting historical results), split
the current deck preparation from the user's local production if
needed, and update chatgpt.md. Verify the Markdown links. No new
enrichment and no generated JSON changes.

**Clarification accepted:** the dialog loop (answering under You),
including committing and pushing that answer, is not a task and does
not require approval. Implementation of the proposed changes does.
Thierry approved the implementation; see
[meta-conventions-001](tasks/meta-conventions-001.md).
