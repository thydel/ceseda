<!-- markdown-toc-generate-toc -->
<!-- https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1036359 -->
<!--
mkdir -p tmp; echo '$table-of-contents$' > tmp/toc.md
< dialog.md pandoc -f gfm -t gfm --toc --toc-depth=6 --template tmp/toc.md --columns=196 | grep -v Table.of.Contents

date -Iminutes
-->

-   [Notes](#notes)
-   [Deck](#deck)
    -   [2026-12-22T22:56+01:00 THIS](#2026-12-22t22560100-this)
        -   [ME](#me)
        -   [You](#you)
-   [Conventions](#conventions)
    -   [2026-12-22T21:31+01:00](#2026-12-22t21310100)
        -   [Me](#me-1)
        -   [You](#you-1)

# Notes

- This MD section are store newest first

# Deck

## 2026-12-23T19:58+01:00 THIS

### ME

- new task
- new deck format
- keep full `ceseda-p2.json`
- use

```
#separator:comma
#html:true
#tags column:3
```

- ne pas inclure importance, danger et fréquence
- put url in href (.e.g `"jq manual","See <a href='https://jqlang.org/manual/'>docs</a>",jq`)
- add tag hierarchy for Livre et Titre (.e.g. "Livre-II::Titre-III") and tag for partie `législative` or `réglementaire`

### You

## 2026-12-22T22:56+01:00

### ME

- new task
- use ceseda-deck-001.json to generate first desk
- for recto change `.chemin` to `.chemin[3:]` (first 3 elts are common to all items)
- propose a way to map json ton two text only entry
- use basic CSV `"Line 1\nLine 2";"Line 1\nLine 2"`

### You

**TL;DR:** Yes: export a two-column UTF-8 semicolon CSV, one record per
card, ready for Anki Basic. One correction before shortening the path:
the 298 selected articles actually span two titles.

The original regex match("Titre II") also matches "Titre III". The
existing deck contains:

- 211 cards: Titre II — CATÉGORIES DE TITRES DE SÉJOUR.
- 87 cards: Titre III — PROCÉDURE ADMINISTRATIVE.

The first component also differs between legislative and regulatory
articles, although the article number usually identifies the part.
Livre IV is common. All 298 paths have more than three components.

I suggest retaining the 298 already selected for this first test,
unless you intended only the 211 Title II articles. If retaining both
titles, include the title as a short label on the front (or omit it
if you explicitly prefer chemin[3:]). Leave the source JSON intact.

Proposed mapping:

- Front: article number, then one line per selected path component.
- Back: summary, newline, "Importance : 5 | Danger : 4 | Fréquence : 5"
  (display null as "indéterminée", not zero), newline, Légifrance URL.

Use real LF characters inside quoted fields rather than literal
backslash-n. Escape embedded double quotes by doubling them.
A standard CSV writer (Python csv, delimiter semicolon, QUOTE_ALL)
handles this automatically. Anki supports multiline quoted fields;
HTML is unnecessary for this first version. See
[Anki text import documentation](https://docs.ankiweb.net/importing/text-files.html).
Import as Basic, map columns to Front and Back, choose semicolon, and
verify the preview. No .apkg or extra dependency at this stage.

Proposed tasks after approval:

- deck-001-csv-prepare (chatgpt): exporter, Make target deck-csv,
  journal, task files, automated CSV round-trip and count check.
- deck-001-csv (user): make deck-csv, then import
  out/ceseda-deck-001.csv into Anki and test the cards.

Decision requested: retain the 298 cards, or restrict to the 211
Title II cards? If retaining 298, keep the short title label, or
strictly use chemin[3:] as requested?

**Decision:** Thierry confirms Title II only (211 cards). The correction
is tracked in [deck-001-fix-001](tasks/deck-001-fix-001.md);
regenerate with make deck before exporting CSV. The original proposal
for the CSV remains to be approved.

**CSV decision:** use jq @csv with commas, no Python for production.
The front uses chemin[3:], the two fields contain real line breaks.
Implementation approved: [preparation](tasks/deck-001-csv-prepare.md)
and [user import](tasks/deck-001-csv.md).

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
