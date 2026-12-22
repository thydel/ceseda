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

# Conventions

## 2026-12-22T21:31+01:00 THIS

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
